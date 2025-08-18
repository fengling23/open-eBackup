import csv
import subprocess
import re
import os
import json
import pathlib
import psutil

from common.exception.common_exception import ErrCodeException
from common.const import ParamConstant, DBLogLevel, ActionResponse
from common.const import ExecuteResultEnum, SubJobStatusEnum, SubJobPriorityEnum, RepositoryDataTypeEnum
from common.util.exec_utils import exec_overwrite_file
from common.common import check_path_legal, check_command_injection, exter_attack
from common.common import output_result_file, output_execution_result_ex, report_job_details, output_execution_result
from common.common_models import ActionResult, SubJobDetails, LogDetail
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError
from hci.common.scp_client import SCPAPIClient
from hci.common.error_code import ErrorCode
from hci.services.resource import ResourceSCP, BackupResourceContext
from hci.logger import log
from hci.services.resource_api import SCPResourceAPI
from hci.common.utils import read_param_file

class BackupApi:
    def __init__(self):
        pass

    @exter_attack
    def allow_backup_in_local_node(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 1: execute allow_backup_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        SCPResourceAPI.check_application(req_id, job_id, sub_job_id, std_in)

    @exter_attack
    def check_backup_job_type(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 2: start execute check_backup_job_type, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_job_id}')
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        try:
            if not scp_info.check_backup_job_type():
                log.error(f"Step 2: execute check_backup_job_type interface failed")
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                                        message=ErrorCode.PARAM_FAILED.value).dict(by_alias=True))
            else:
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))
                log.info(f"Step 2: execute check_backup_job_type interface success")
        finally:
            scp_info.clean_auth_info()

    def query_job_permission(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 3: execute query_job_permission, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))
        log.info(f"Step 3: execute query_job_permission interface success")

    @exter_attack
    def backup_prerequisite(req_id, job_id, sub_job_id, std_in):
        log.info(f'Step 4: execute backup prepare, jod id: {job_id}.')
        response = ActionResponse()
        output_result_file(req_id, response.dict(by_alias=True))
        log_detail = LogDetail(logInfo="plugin_execute_prerequisit_task_success_label",
                                logLevel=DBLogLevel.INFO.value)
        sub_dict = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, progress=100, logDetail=[log_detail],
                                 taskStatus=SubJobStatusEnum.COMPLETED.value)
        report_job_details(req_id, sub_dict)
        log.info(f"execute backup_prerequisite interface success,job_id:{job_id}")

    @exter_attack
    def backup_prerequisite_progress(req_id, job_id, sub_id):
        """
        功能描述：备份前置任务进度上报
        参数：
        @req_id： 请求ID
        @job_id： 主任务任务ID
        @sub_id： 子任务ID
        返回值：
        """
        log.info(
            f'Start execute backup_prerequisite_job_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}.')
        progress = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100,
                                 taskStatus=SubJobStatusEnum.COMPLETED.value)
        output_result_file(req_id, progress.dict(by_alias=True))

    @exter_attack
    def backup_gen_sub_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 5: execute backup_gen_sub_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        sub_job_array = []
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        try:
            
            sub_job = scp_info.get_sub_job()
            sub_job_array.append(sub_job)
            log.debug(f"Sub_job arrary!:{sub_job_array}")
            output_result_file(req_id, sub_job_array)
            log.info(f"step 5: execute backup_gen_sub_job interface success")
        finally:
            scp_info.clean_auth_info()

    @exter_attack
    def backup(req_id, job_id, sub_job_id, std_in):
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        scp_client = SCPAPIClient(req_id, scp_info)
        vm_list = scp_info.get_vm_id()
        success_backup_resources_list = []
        all_vm_result = True
        snap_vm_list = []
        try:
            for vm_id in vm_list:
                vm_backup_resource = {}

                #open cbt func
                if scp_client.query_cbt_status(vm_id) is False:
                    if scp_client.update_cbt(vm_id, "enable") is False:
                        log.error(f"Failed to open CBT for VM {vm_id}.")
                        continue
                log.info(f"CBT opened successfully for VM {vm_id}.")

                # create snapshot for vm
                snap_id = scp_client.create_snapshot_for_vm(vm_id)
                if snap_id is None:
                    log.error(f"Failed to create snapshot for VM {vm_id}.")
                    continue
                log.info(f"Snapshot {snap_id} created successfully for VM {vm_id}.")
                snap_vm_list.append((vm_id, snap_id))

                # get changed areas for vm
                cbt_dict = scp_client.get_snapshot_cbt(snap_id, vm_id, None, last_checkpoint_id=scp_info.get_vm_checkpoint(vm_id))
                if cbt_dict is None:
                    log.error(f"Failed to retrieve changed areas for VM {vm_id}, snapshot {snap_id}.")
                    scp_client.delete_snapshot(vm_id, snap_id)
                    snap_vm_list.remove((vm_id, snap_id))
                    continue
                log.info(f"Changed areas for VM {vm_id} with snapshot {snap_id}: {cbt_dict}")

                # generate backup resource info
                vm_backup_resource["vm_id"] = vm_id
                vm_backup_resource["snap_id"] = snap_id
                vm_backup_resource["changed_areas"] = cbt_dict
                vm_backup_resource["backup_time"] = scp_client.get_snapshot_time(vm_id, snap_id)
                vm_backup_resource["boot_disk"] = scp_client.get_snapshot_bootdisk(vm_id, snap_id)
                vm_backup_resource["checkpoint_id"] = scp_client.get_snapshot_checkpoint(vm_id, snap_id)
                vm_backup_resource["request_id"] = req_id
                vm_backup_resource["vm_conf"] = scp_client.get_snapshot_vmconf(vm_id, snap_id)

                # according to backup resource，generate cbt csv & raw disk copy path
                for disk_id, vm_changed_areas in vm_backup_resource['changed_areas'].items():
                    changed_areas_path = os.path.join(scp_info.meta_path, f"{req_id}_cbt_{snap_id}_{vm_id}_{disk_id}.csv")
                    backup_copy_path = os.path.join(scp_info.data_path, f"{req_id}_disk_{snap_id}_{vm_id}_{disk_id}.raw")
                    with open(changed_areas_path, 'w', newline='') as csvfile:
                        fieldnames = ['start', 'length']
                        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                        for item in vm_changed_areas:
                            writer.writerow(item)
                    size_byte = scp_client.get_vm_disk_size(vm_id, snap_id, disk_id)
                    with open(backup_copy_path, "wb") as f:
                        f.truncate(size_byte)
                    vm_backup_resource['cbt_file'][disk_id] = changed_areas_path
                    vm_backup_resource['copy_path'][disk_id] = backup_copy_path
                    vm_backup_resource['size_byte'][disk_id] = size_byte

                # according to backup_resource generate scp backup_resource and execute backup for all disk
                with BackupResourceContext(scp_client, vm_backup_resource['vm_id'], "BACKUP") as ca_cert:
                    vm_backup_resource['ca_cert'] = ca_cert
                    vm_result = True
                    for disk_id, cbt_file in vm_backup_resource['cbt_file'].items():
                        if vm_result is False:
                            log.error(f"Skipping backup for VM {vm_backup_resource['vm_id']} disk {disk_id} due to previous failure.")
                            os.remove(vm_backup_resource['copy_path'][disk_id])
                            os.remove(cbt_file)
                            continue
                        disk_result = scp_client.execute_backup(vm_backup_resource, disk_id, cbt_file, vm_backup_resource['copy_path'][disk_id])
                        if disk_result is False:
                            vm_result = False
                            all_vm_result = False
                            log.error(f"Failed to backup VM {vm_backup_resource['vm_id']} disk {disk_id}.")
                            continue
                        log.info(f"Backup completed for VM {vm_backup_resource['vm_id']} disk {disk_id}.")

                    if vm_result is True:
                        log.info(f"Backup completed for VM {vm_backup_resource['vm_id']}.")
                        success_backup_resources_list.append(vm_backup_resource)

                # delete snapshot after backup
                scp_client.delete_snapshot(vm_id, snap_id)
                snap_vm_list.remove((vm_id, snap_id))
                #scp_client.update_cbt(vm_id, "disable")

            # generate copy info file
            if success_backup_resources_list is not None:
                copy_info_path = os.path.join(scp_info.cache_path, f"copy_info_{job_id}")
                output_execution_result(copy_info_path, json.dumps(success_backup_resources_list))

            if all_vm_result == False:
                log.error(f"Backup failed for VM.")
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.ERROR,
                                                        message=f"Backup failed for VM.").dict(by_alias=True))
            else:
                log.info(f"Backup completed for VM.")
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS,
                                                        message=f"Backup completed successfully.").dict(by_alias=True))
        except Exception as ex:
            log.error(f"Backup failed with exception: {ex}")
            output_result_file(req_id, ActionResult(code=ExecuteResultEnum.ERROR,
                                                    message=f"Backup failed with exception: {ex}").dict(by_alias=True))
        finally:
            if snap_vm_list is not None:
                for vm_id, snap_id in snap_vm_list:
                    scp_client.delete_snapshot(vm_id, snap_id)
                    log.info(f"Snapshot {snap_id} for VM {vm_id} deleted after backup.")
            scp_info.clean_auth_info()

    @exter_attack
    def backup_vms_sametime(req_id, job_id, sub_job_id, std_in):
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        scp_client = SCPAPIClient(req_id, scp_info)
        vm_list = scp_info.get_vm_id()

        try:
            #open cbt func
            for vm_id in vm_list:
                if (scp_client.query_cbt_status(vm_id)):
                    log.info(f"CBT is already opened for VM {vm_id}.")
                    continue

                if scp_client.update_cbt(vm_id, "enable") is False:
                    log.error(f"Failed to open CBT for VM {vm_id}.")
                    output_result_file(req_id, ActionResult(code=ExecuteResultEnum.ERROR,
                                                            message=f"Failed to open CBT for VM {vm_id}.").dict(by_alias=True))
                    return
                log.info(f"CBT opened successfully for VM {vm_id}.")

            #create snapshot for vm
            snap_vm_list = []
            for vm_id in vm_list:
                snap = scp_client.create_snapshot_for_vm(vm_id)
                if not snap:
                    log.error(f"Failed to create snapshot for VM {vm_id}.")
                    output_result_file(req_id, ActionResult(code=ExecuteResultEnum.ERROR,
                                                            message=f"Failed to create snapshot for VM {vm_id}.").dict(by_alias=True))
                    return
                snap_vm_list.append((snap, vm_id))
                log.info(f"CBT opened successfully for VM {vm_id} {snap}.")

            #get changed areas for vm, generate backup resource info
            backup_type = scp_info.get_backup_type()
            backup_resources_list = []
            vm_backup_resource = {}

            for snap, vm_id in snap_vm_list:
                cbt_dict = scp_client.get_snapshot_cbt(snap, vm_id, None, last_checkpoint_id=scp_info.get_vm_checkpoint(vm_id))
                if cbt_dict is None:
                    log.error(f"Failed to retrieve changed areas for VM {vm_id}, snapshot {snap}.")
                    return
                vm_backup_resource["vm_id"] = vm_id
                vm_backup_resource["snap_id"] = snap
                vm_backup_resource["changed_areas"] = cbt_dict
                vm_backup_resource["backup_time"] = scp_client.get_snapshot_time(vm_id, snap)
                vm_backup_resource["boot_disk"] = scp_client.get_snapshot_bootdisk(vm_id, snap)
                vm_backup_resource["checkpoint_id"] = scp_client.get_snapshot_checkpoint(vm_id, snap)
                vm_backup_resource["request_id"] = req_id
                vm_backup_resource["vm_conf"] = scp_client.get_snapshot_vmconf(vm_id, snap_id)
                log.info(f"Changed areas for VM {vm_id} with snapshot {snap}: {vm_backup_resource}")
                backup_resources_list.append(vm_backup_resource)

            # 遍历backup_source 生成 cbt csv, update backup_resources_list cbt 和 copy path
            for backup_resource in backup_resources_list:
                log.info(f"Changed areas for VM {backup_resource['vm_id']}, disk {backup_resource['disk_id']}, {backup_resource['changed_areas']}")
                vm_id = backup_resource['vm_id']
                snap_id = backup_resource['snap_id']
                for disk_id, vm_changed_areas in backup_resource['changed_areas'].items():
                    changed_areas_path = os.path.join(scp_info.meta_path, f"{req_id}_cbt_{snap_id}_{vm_id}_{disk_id}.csv")
                    backup_copy_path = os.path.join(scp_info.data_path, f"{req_id}_disk_{snap_id}_{vm_id}_{disk_id}.raw")
                    with open(changed_areas_path, 'w', newline='') as csvfile:
                        fieldnames = ['start', 'length']
                        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                        for item in vm_changed_areas:
                            writer.writerow(item)

                    size_byte = scp_client.get_vm_disk_size(vm_id, snap_id, disk_id)
                    with open(backup_copy_path, "wb") as f:
                        f.truncate(size_byte)
                    backup_resource['cbt_file'][disk_id] = changed_areas_path
                    backup_resource['copy_path'][disk_id] = backup_copy_path
                    backup_resource['size_byte'][disk_id] = size_byte

            # 根据backup_resource 创建备份资源 并执行备份, 因为存在更新,创建,销毁的操作，这里采用上下文管理器维护备份资源
            all_vm_result = True
            success_backup_resources_list = []
            for backup_resource in backup_resources_list:
                with BackupResourceContext(scp_client, backup_resource['vm_id'], "BACKUP") as ca_cert:
                    backup_resource['ca_cert'] = ca_cert
                    vm_result = True
                    for disk_id, cbt_file in backup_resource['cbt_file'].items():
                        if vm_result is False:
                            log.error(f"Skipping backup for VM {backup_resource['vm_id']} disk {disk_id} due to previous failure.")
                            os.remove(backup_resource['copy_path'][disk_id])
                            os.remove(cbt_file)
                            continue
                        disk_result = scp_client.execute_backup(backup_resource, disk_id, cbt_file, backup_resource['copy_path'][disk_id])
                        if disk_result is False:
                            vm_result = False
                            all_vm_result = False
                            log.error(f"Failed to backup VM {backup_resource['vm_id']} disk {disk_id}.")
                            continue
                        log.info(f"Backup completed for VM {backup_resource['vm_id']} disk {disk_id}.")

                    if vm_result is True:
                        log.info(f"Backup completed for VM {backup_resource['vm_id']}.")
                        success_backup_resources_list.append(backup_resource)
            # 输出备份结果
            if success_backup_resources_list is not None:
                copy_info_path = os.path.join(scp_info.cache_path, f"copy_info_{job_id}")
                output_execution_result(copy_info_path, json.dumps(success_backup_resources_list))

            if all_vm_result == False:
                log.error(f"Backup failed for VM.")
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.ERROR,
                                                        message=f"Backup failed for VM.").dict(by_alias=True))
            else:
                log.info(f"Backup completed for VM.")
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS,
                                                        message=f"Backup completed successfully.").dict(by_alias=True))
        except Exception as ex:
            log.error(f"Backup failed with exception: {ex}")
            output_result_file(req_id, ActionResult(code=ExecuteResultEnum.ERROR,
                                                    message=f"Backup failed with exception: {ex}").dict(by_alias=True))
        finally:
            if snap_vm_list is not None:
                for snap, vm_id in snap_vm_list:
                    scp_client.delete_snapshot(vm_id, snap)
                    log.info(f"Snapshot {snap} for VM {vm_id} deleted after backup failure.")
            scp_info.clean_auth_info()

    @exter_attack
    def backup_post_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 7: execute backup_post_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        try:
            output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))
            log.info(f"Step 7: execute backup_post_job interface success")
            return ExecuteResultEnum.SUCCESS
        finally:
            scp_info.clean_auth_info()

    @exter_attack
    def backup_post_job_progress(req_id, job_id, sub_id, std_in):
        progress_info = SubJobDetails(taskId=job_id, subTaskId=sub_id, taskStatus=SubJobStatusEnum.COMPLETED.value,
                                      logDetail=[], progress=100,
                                      dataSize=0, speed=0, extendInfo=None)
        output_result_file(req_id, progress_info.dict(by_alias=True))
        return ExecuteResultEnum.SUCCESS

    @exter_attack
    def query_backup_copy(req_id, job_id, sub_id, std_in):
        scp_info = ResourceSCP(req_id, job_id, sub_id)
        copy_info_path = os.path.join(scp_info.cache_path, f"copy_info_{scp_info.job_id}")
        copy_json = read_param_file(copy_info_path)
        output_result_file(req_id, copy_json)

    @exter_attack
    def abort_job(req_id, job_id, sub_job_id, std_in):
        """
        终止备份任务
        :return: boolean，True代表终止成功，False代表终止失败
        """
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        scp_info.clean_auth_info()
        aborting_file = os.path.join(scp_info.cache_path, "abort.ing")
        try:
            pathlib.Path(aborting_file).touch()
        except Exception as ex:
            log.error(f"Failed to create aborting file, job id: {job_id}. "
                      f"Exception info: {ex}.")
            report_job_details(req_id,
                               SubJobDetails(taskId=job_id,
                                             subTaskId=sub_job_id,
                                             progress=0,
                                             logDetail=[],
                                             taskStatus=SubJobStatusEnum.ABORTED_FAILED.value))
            return False
        pid_list = psutil.pids()
        for pid in pid_list:
            try:
                process = psutil.Process(pid)
            except Exception as err:
                log.error(f"Get process err: {err}.")
                continue
            cmd = process.cmdline()
            if 'python3' in cmd and (job_id in cmd and
                                     req_id not in cmd):
                process.terminate()
                log.info(f"The backup task has been terminated, job id: {job_id}.")
                break
        aborted_file = os.path.join(scp_info.cache_path, "abort.done")
        try:
            os.rename(aborting_file, aborted_file)
        except Exception as ex:
            log.error(f"Failed to create aborted file, job id: {job_id}. "
                      f"Exception info: {ex}.")
            report_job_details(req_id, SubJobDetails(taskId=job_id,
                                                     subTaskId=sub_job_id,
                                                     progress=0,
                                                     logDetail=[],
                                                     taskStatus=SubJobStatusEnum.ABORTED_FAILED.value))
            return False
        report_job_details(req_id, SubJobDetails(taskId=job_id,
                                                 subTaskId=sub_job_id,
                                                 progress=0,
                                                 logDetail=[],
                                                 taskStatus=SubJobStatusEnum.ABORTED.value))
        log.info(f"Succeed to abort backup job, job id: {job_id}.")
        return True