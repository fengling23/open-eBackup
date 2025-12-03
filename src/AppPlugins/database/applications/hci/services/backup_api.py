import csv
import sys
import os
import json
import pathlib
import psutil
import copy
import platform
from collections import Counter
from pydantic import BaseModel, Field
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError

from common.exception.common_exception import ErrCodeException

from common.const import ParamConstant, DBLogLevel, ExecuteResultEnum, SubJobStatusEnum, ReportDBLabel
from common.util.exec_utils import exec_overwrite_file
from common.common import exter_attack, read_tmp_json_file
from common.common import output_result_file, report_job_details, output_execution_result
from common.common_models import ActionResult, SubJobDetails, LogDetail
from hci.comm.scp_client import SCPAPIClient
from hci.comm.error_code import ErrorCode
from hci.services.backup_para import BackupPara
from hci.services.backup_resource import BackupResourceContext, SnapshotContext
from hci.logger import log
from hci.comm.utils import read_param_file, report_copy_info_by_rpc_tool
from hci.comm.struct import ActionResponse, Progress, BackupErrCode

class BackupApi:
    def __init__(self):
        pass

    def is_condition_satisfied(req_id, job_id, sub_id, std_in):
        """
        功能描述: 检查HCI项目连通性
        """
        scp_info = BackupPara(req_id, job_id, sub_id)
        auth_info = scp_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info) 
        result_path = os.path.join(ParamConstant.RESULT_PATH, f"result{req_id}")

        try:
            body_err_code = ExecuteResultEnum.SUCCESS.value
            err_code = ExecuteResultEnum.SUCCESS.value
            err_msg = "check condition success!"
            if not scp_client.get_public_key():
                err_code = ExecuteResultEnum.INTERNAL_ERROR
                body_err_code = ExecuteResultEnum.INTERNAL_ERROR
                err_msg = "check connection failed!"
                log.error(f"scp status: disconnected req:{req_id}.")
                return
            log.info(f"scp status: connected req:{req_id}.")

            if scp_client.check_sanfor_backup_exists() is False:
                err_code = ExecuteResultEnum.INTERNAL_ERROR
                body_err_code = ExecuteResultEnum.INTERNAL_ERROR
                err_msg = "not found sanfor backup vddk"
                log.error(f"sanfor backup status: not installed req:{req_id}.")
                return
            log.info(f"sanfor backup status: installed req:{req_id}.")

        except ErrCodeException as err:
            body_err_code = err.error_code
            err_code = err.error_code
            err_msg = err.error_message
            log.error(f"check connection ErrCodeException failed.{err}")
        except HTTPError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "check connection HTTPError failed."
            log.error(f"check connection HTTPError failed.{err}")
        except MaxRetryError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "check connection MaxRetryError failed."
            log.error(f"check connection MaxRetryError failed.{err}")
        except Exception as e:
            body_err_code = ErrorCode.OPERATION_FAILED
            err_code = ErrorCode.OPERATION_FAILED
            err_msg = f"check connection unknown error:{e}"
            log.error(f"check connection unknown error:{e}")
        finally:
            exec_overwrite_file(result_path, {"code": err_code, "bodyErr": body_err_code, "message": err_msg})
            scp_info.clean_auth_info()

    @exter_attack
    def allow_backup_in_local_node(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 1: execute allow_backup_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        BackupApi.is_condition_satisfied(req_id, job_id, sub_job_id, std_in)

    @exter_attack
    def check_backup_job_type(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 2: start execute check_backup_job_type, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_job_id}')
        scp_info = BackupPara(req_id, job_id, sub_job_id)
        try:
            if not scp_info.check_backup_job_type():
                log.error(f"Step 2: execute check_backup_job_type interface failed")
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                                        message=ErrorCode.PARAM_FAILED.value).dict(by_alias=True))
            else:
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))
                log.info(f"step 2: execute check_backup_job_type interface success")
        finally:
            scp_info.clean_auth_info()

    def query_job_permission(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'step 3: execute query_job_permission, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))

    @exter_attack
    def backup_prerequisite(req_id, job_id, sub_job_id, std_in):
        log.info(f'step 4: start execute backup prepare, jod id: {job_id}.')
        try:
            if platform.system().lower() == "windows":
                progress_path = ParamConstant.WINDOWS_RESULT_PATH
            else:
                progress_path = ParamConstant.RESULT_PATH
            backup_info = BackupPara(req_id, job_id, sub_job_id)
            storage_threshold = backup_info.cap_threshold
            BackupApi.update_backup_preprogress(SubJobStatusEnum.RUNNING.value, BackupErrCode.BACKUP_SUCCESS, 0, storage_threshold, progress_path, job_id)

            vm_id = backup_info.get_backup_vmid()
            if vm_id is None:
                raise Exception(f"vm_id is None, please check the input param.") 
            auth_info = backup_info.get_auth_info()
            scp_client = SCPAPIClient(req_id, auth_info)

            #compute cur storage
            storage_id, storage_name = scp_client.get_vm_storage_id(vm_id)
            if not storage_id:
                raise Exception(f"vm_id {storage_id} get sotrage failed, please check the input param.") 
            result = scp_client.is_storage_available_capacity(storage_id, storage_threshold)
            if result is False:
                raise Exception(f"storage_id {storage_id} get available capacity failed, please check the input param.")
            BackupApi.update_backup_preprogress(SubJobStatusEnum.COMPLETED.value, BackupErrCode.BACKUP_SUCCESS, storage_name, storage_threshold, progress_path, job_id)
        except Exception as e:
                BackupApi.update_backup_preprogress(SubJobStatusEnum.FAILED.value, BackupErrCode.BACKUP_SUCCESS, storage_name, storage_threshold, progress_path, job_id)


    @exter_attack
    def backup_prerequisite_progress(req_id, job_id, sub_id, std_in):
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
        
        if platform.system().lower() == "windows":
            progress_path = ParamConstant.WINDOWS_RESULT_PATH
        else:
            progress_path = ParamConstant.RESULT_PATH
        file_name = "BackupPreProgress" + job_id
        progress_file = os.path.join(progress_path, file_name)

        try:
            progress_info = BackupApi.get_file_json_info(progress_file)
        except Exception as ex:
            log.error(f"Failed to read progress json file, job id: {job_id}. Exception info: {ex}.")
            return False
        log.info(f"Progress info: {progress_info}, job id: {job_id}.")
        if progress_info is None:
            output = SubJobDetails(taskId=job_id, subTaskId=sub_id, taskStatus=SubJobStatusEnum.INITIALIZING.value,
                                   progress=Progress.PROGRESS_ZERO, logDetail=[], dataSize=0)
            output_result_file(req_id, output.dict(by_alias=True))
            return False

        status = progress_info.get("status", SubJobStatusEnum.RUNNING.value)
        storage_id = progress_info.get("storage_id", 0)
        storage_threshold = progress_info.get("storage_threshold", 0)
        if status == SubJobStatusEnum.COMPLETED.value:
            progress = Progress.PROGRESS_HUNDRED
        else:
            progress = Progress.PROGRESS_THIRTY

        if status == SubJobStatusEnum.FAILED.value:
            error_code = progress_info.get("error_code", BackupErrCode.BACKUP_FAILED_STORAGE)
            log_detail = LogDetail(logInfo=ReportDBLabel.BACKUP_STORAGE_ABNORMAL, logInfoParam=[storage_id],
                                   logLevel=DBLogLevel.ERROR.value, logDetail=error_code)
            log_detail_threshold = LogDetail(logInfo=ReportDBLabel.BACKUP_STORAGE_EXCEED_LIMIT, logInfoParam=[storage_id, str(storage_threshold)],
                                   logLevel=DBLogLevel.ERROR.value, logDetail=error_code)
            output = SubJobDetails(taskId=job_id, subTaskId=sub_id, taskStatus=status,
                                   progress=progress, logDetail=[log_detail_threshold, log_detail])
            os.remove(progress_file)
        else:
            output = SubJobDetails(taskId=job_id, subTaskId=sub_id, taskStatus=status,
                                   progress=progress)
            if status == SubJobStatusEnum.COMPLETED.value:
                os.remove(progress_file)
        output_result_file(req_id, output.dict(by_alias=True))
        log.info(f"SubJobDetails: {output.dict(by_alias=True)}, job id: {job_id}.")

    @exter_attack
    def backup_gen_sub_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 5: execute backup_gen_sub_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        sub_job_array = []
        scp_info = BackupPara(req_id, job_id, sub_job_id)
        try:
            
            sub_job = scp_info.get_sub_job()
            sub_job_array.append(sub_job)
            log.debug(f"Sub_job arrary!:{sub_job_array}")
            output_result_file(req_id, sub_job_array)
            log.info(f"step 5: execute backup_gen_sub_job interface success")
        finally:
            scp_info.clean_auth_info()

    @exter_attack
    def handle_signal(signum, frame):
        log.info(f"received signal {signum}, prepare to exit...")
        sys.exit(0)

    @exter_attack
    def get_file_json_info(copy_info_file):
        try:
            with open(copy_info_file, 'r') as file:
                data = json.load(file)
                return data
        except FileNotFoundError:
            log.info(f"not found '{copy_info_file}'")
            return {}
        except json.JSONDecodeError:
            log.info(f"json format error")
            return {}
        except Exception as e:
            log.info(f"failed parse file {str(e)}")
            return {}

    def update_backup_progress(task_status, task_datasize, task_errcode, progress_path, err_label=None):
        progress_dict = {}
        progress_dict["status"] = task_status
        progress_dict["data_size"] = task_datasize / 1024
        progress_dict["error_code"] = task_errcode
        progress_dict["error_label"] = err_label
        exec_overwrite_file(os.path.join(progress_path, "BackupProgress"), progress_dict)

    def turbo_mode_status(scp_client:SCPAPIClient, vm_id, snap_id):
        snap_info = scp_client.get_snapshot_info(vm_id, snap_id)
        if snap_info is None:
            log.error(f"failed get snap info for vm {vm_id} and snapshot {snap_id}.")
            return None
        turbo_enable = snap_info.get("vmconf",{}).get("advanced_option", {}).get("turbo_mode_enabled", False)
        if turbo_enable is True:
            return True
        return False

    def have_internal_qcow2(scp_client:SCPAPIClient, vm_id):
        snap_list = scp_client.get_snapshot_list(vm_id)
        for snap in snap_list:
            if snap["type"] == "qcow2":
                return True
        return False

    @exter_attack
    def is_backup_content_equal(copy_info_path, cur_disk_ids:list):
        copy_info_last = BackupApi.get_file_json_info(copy_info_path)
        last_disk_num = copy_info_last.get("disk_num", 0)
        if last_disk_num == 0:
            return False
        last_disk_ids = copy_info_last.get("disks_id", [])
        if len(last_disk_ids) == 0:
            return False
        if len(cur_disk_ids) != last_disk_num or Counter(cur_disk_ids) != Counter(last_disk_ids):
            return False
        else:
            return True

    @exter_attack
    def query_backup_progress(req_id, job_id, sub_job_id, std_in):
        """
        查询备份进度
        :return: boolean,True代表备份成功,False代表备份失败
        """
        backup_info = BackupPara(req_id, job_id, sub_job_id)
        progress_file = os.path.join(backup_info.cache_path, "BackupProgress")
        try:
            progress_info = BackupApi.get_file_json_info(progress_file)
        except Exception as ex:
            log.error(f"Failed to read progress json file, job id: {job_id}. Exception info: {ex}.")
            return False
        log.info(f"Progress info: {progress_info}, job id: {job_id}.")
        if progress_info is None:
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=SubJobStatusEnum.INITIALIZING.value,
                                   progress=Progress.PROGRESS_ZERO, logDetail=[], dataSize=0)
            output_result_file(req_id, output.dict(by_alias=True))
            return False

        status = progress_info.get("status", SubJobStatusEnum.RUNNING.value)
        data_size = progress_info.get("data_size", 0)
        if status == SubJobStatusEnum.COMPLETED.value:
            progress = Progress.PROGRESS_HUNDRED
        else:
            progress = Progress.PROGRESS_FORTY
        progress_record = os.path.realpath(os.path.join(backup_info.cache_path, "BackupStart"))
        
        if status == SubJobStatusEnum.FAILED.value:
            error_code = progress_info.get("error_code", BackupErrCode.BACKUP_FAILED)
            log_summary = LogDetail(logInfo=ReportDBLabel.BACKUP_SUB_FAILED, logInfoParam=[sub_job_id],
                                   logLevel=DBLogLevel.ERROR.value, logDetail=error_code)
            log_summary_list = [log_summary]
            log_detail_list = []
            error_label = progress_info.get("error_label", None)
            if error_label is not None:
                log_detail = LogDetail(logInfo=error_label, logInfoParam=[sub_job_id],
                            logLevel=DBLogLevel.ERROR.value, logDetail=error_code)
                log_detail_list.append(log_detail)
            log_total = log_detail_list + log_summary_list
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=status,
                                   progress=progress, logDetail=log_total)
        elif not os.path.exists(progress_record):
            pathlib.Path(progress_record).touch()
            log_detail = LogDetail(logInfo=ReportDBLabel.BACKUP_SUB_START_COPY, logInfoParam=[sub_job_id],
                                   logLevel=DBLogLevel.INFO.value)
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=status,
                                   progress=progress, logDetail=[log_detail], dataSize=data_size)
        else:
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=status,
                                   progress=progress, dataSize=data_size)
        output_result_file(req_id, output.dict(by_alias=True))
        log.info(f"SubJobDetails: {output.dict(by_alias=True)}, job id: {job_id}.")
        return True

    @exter_attack
    def backup(req_id, job_id, sub_job_id, std_in):
        backup_info = BackupPara(req_id, job_id, sub_job_id)
        auth_info = backup_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        copy_info = {}
        backup_size = 0
        change_id = 0
        err_label = None
        BackupApi.update_backup_progress(SubJobStatusEnum.RUNNING.value, backup_size, BackupErrCode.BACKUP_SUCCESS, backup_info.cache_path)
        try:
            vm_id = backup_info.get_backup_vmid()
            if vm_id is None:
                raise Exception(f"vm_id is None, please check the input param.")
            copy_info_path = os.path.join(backup_info.meta_path, f"copy_info_{vm_id}")
            cur_vm_info = scp_client.list_vm_info(vm_id)
            vm_status = cur_vm_info.get("status", None)
            abandon_list = ["lost", "clone", "backup", "recovery", "run_backup", "deleting", "snapshotting", "creating", 
                            "migrate", "deriving","tpl_updating", "tpl_moving", "tpl_syncing", "paused_io_error", "overdue"]
            if vm_status is None or vm_status in abandon_list:
                err_label = ReportDBLabel.BACKUP_VM_STATUS_NOTSUPPORT
                raise Exception(f"vm:{vm_id} status {vm_status}, not support backup.")

            result = scp_client.get_instant_vm(vm_id)
            if result == "1":
                err_label = ReportDBLabel.BACKUP_VM_IS_INSTANT
                raise Exception(f"vm:{vm_id} is instant vm, not support backup.")

            encrypt_status = scp_client.get_vm_encrypted(vm_id)
            if encrypt_status is None:
                raise Exception(f"vm:{vm_id} encrypted status get failed, not support backup.")

            disk_support_list = ["derive_disk", "new_disk", "exist_disk"]
            if backup_info.is_all_disk() == "False":
                disk_list = backup_info.get_disk_list()
                if not disk_list:
                    raise Exception(f"disk backup not get disk list.")
                for disk_id in disk_list:
                    disk_type = scp_client.get_disk_type(vm_id, disk_id)
                    if disk_type not in disk_support_list:
                        err_label = ReportDBLabel.BACKUP_VM_DISK_NOTSUPPORT
                        raise Exception(f"vm:{vm_id} disk {disk_id} type {disk_type} not support backup, stop backup.")
            else:
                disk_support = scp_client.disk_support_backup(vm_id, disk_support_list)
                if disk_support is False:
                    err_label = ReportDBLabel.BACKUP_VM_DISK_NOTSUPPORT
                    raise Exception(f"vm:{vm_id} have disk not support backup, stop backup.")

            backup_decr = "None"
            if backup_info.is_full_backup():
                change_id = 0
                backup_decr = "full-backup"
            elif backup_info.is_incr_backup():
                cur_disk_ids = []
                if backup_info.is_all_disk() == "False":
                    cur_disk_ids = backup_info.get_disk_list()
                else:
                    cur_disk_list = cur_vm_info.get("disks", [])
                    for disk in cur_disk_list:
                        disk_id = disk.get("id")
                        if disk_id is not None:
                            cur_disk_ids.append(disk_id)
                    
                # disk num changed, changed to full backup
                if BackupApi.is_backup_content_equal(copy_info_path, cur_disk_ids) is False:
                    change_id = 0
                    backup_info.change_full_backup()
                    backup_decr = "full-backup"
                    log.info(f"last backup content is diff from cur backup content, for vm {vm_id}, change to full-backup.")
                else:
                    backup_decr = "incr-backup"
                    change_id = BackupApi.get_file_json_info(copy_info_path).get("checkpoint_id", None)
                    if not change_id:
                        raise Exception(f"get vm:{vm_id} pre-snapshot change id failed.")
            log.info(f"backup type : {backup_decr}, checkpoint id :{change_id}")

            # enable cbt, cbt unavailable need reset or cbt disable unexpectly in incr-backup, then change to full-backup
            cbt_status, is_reset = scp_client.query_cbt_status(vm_id)
            if cbt_status is False:
                if scp_client.update_cbt(vm_id, "enable") is False:
                    raise Exception(f"failed to open cbt for vm {vm_id}.")
                change_id = 0
                backup_decr = "full-backup"
                log.info(f"last cbt is disable, for vm {vm_id}, change to full-backup.")
            if is_reset is True:
                change_id = 0
                backup_decr = "full-backup"
                log.info(f"cbt reset for vm {vm_id}, change to full-backup.")
            log.info(f"cbt enable successfully for vm {vm_id}, cbt last status: {cbt_status} cbt reset {is_reset}.")

            if BackupApi.have_internal_qcow2(scp_client, vm_id) is True:
                err_label = ReportDBLabel.BACKUP_VM_SNAPSHOT_NOTSUPPORT
                raise Exception(f"the vm: {vm_id} not support backup, because of have inter qcow2 snapshot, please remove all snapshot.")

            if change_id == 0:
                if os.path.exists(copy_info_path):
                    copy_info_last = BackupApi.get_file_json_info(copy_info_path)
                    last_disk_ids = copy_info_last.get("disks_id", [])
                    for disk_id in last_disk_ids:
                        last_backup_copy_path = os.path.join(backup_info.data_path, f"{disk_id}.raw")
                        if os.path.exists(last_backup_copy_path):
                            os.remove(last_backup_copy_path)
                            log.info(f"backup type is full-backup, remove disk {disk_id} copy before")

            # create snapshot
            with SnapshotContext(scp_client, vm_id) as snap_id:
                if BackupApi.turbo_mode_status(scp_client, vm_id, snap_id) is True:
                    err_label = ReportDBLabel.BACKUP_VM_TURBO_NOTSUPPORT
                    raise Exception(f"the vm: {vm_id} not support backup, because of enable turbo(spdk) mode.")
                with BackupResourceContext(scp_client, vm_id, "BACKUP") as ca_cert:

                    # get disk size list
                    disk_size_list = []
                    if backup_info.is_all_disk() == "False":
                        disk_list = backup_info.get_disk_list()
                        if not disk_list:
                            raise Exception(f"disk backup not get disk list.")
                        for disk_id in disk_list:
                            disk_size = scp_client.get_vm_disk_size(vm_id, snap_id, disk_id)
                            disk_size_list.append((disk_id, disk_size))

                    # get changed areas for vm
                    increase_cbt_dict = scp_client.get_snapshot_cbt(snap_id, vm_id, disk_size_list, change_id)
                    if increase_cbt_dict is None:
                        if change_id != 0:
                            log.info(f"retrieve changed areas for vm {vm_id}, snapshot {snap_id}, last change id {change_id}, change to full-backup")
                            change_id = 0
                            increase_cbt_dict = scp_client.get_snapshot_cbt(snap_id, vm_id, disk_size_list, change_id)
                            if increase_cbt_dict is None:
                                raise Exception(f"change to full-backup, failed to retrieve changed areas for vm {vm_id}, snapshot {snap_id}")
                        else:
                            raise Exception(f"full-backup, failed to retrieve changed areas for vm {vm_id}, snapshot {snap_id}")
                    log.info(f"cbt success get for vm {vm_id} with snapshot {snap_id} checkpoint {change_id}")

                    # save full cbt for restore vm
                    full_cbt_dict = scp_client.get_snapshot_cbt(snap_id, vm_id, disk_size_list, 0)
                    if full_cbt_dict is None:
                        raise Exception(f"failed to retrieve full changed areas for vm {vm_id}, snapshot {snap_id}.")
                    copy_info['disk_data_size'] = {}
                    for disk_id, full_vm_changed_areas in full_cbt_dict.items():
                        full_disk_data_size = 0
                        full_changed_areas_path = os.path.join(backup_info.meta_path, f"restore_{vm_id}_{disk_id}.csv")
                        if os.path.exists(full_changed_areas_path):
                            os.remove(full_changed_areas_path)
                        with open(full_changed_areas_path, 'w', newline='') as csvfile:
                            fieldnames = ['start', 'length']
                            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                            for item in full_vm_changed_areas:
                                writer.writerow(item)
                                full_disk_data_size += int(item['length'])
                        # copy info record full data size 
                        copy_info['disk_data_size'][disk_id] = full_disk_data_size

                    # generate backup resource info
                    copy_info["vm_id"] = vm_id
                    copy_info["encrypt_status"] = encrypt_status
                    copy_info["snap_id"] = snap_id
                    copy_info["changed_areas"] = increase_cbt_dict
                    copy_info["backup_time"] = scp_client.get_snapshot_time(vm_id, snap_id)
                    copy_info["boot_disk"] = scp_client.get_snapshot_bootdisk(vm_id, snap_id)
                    copy_info["checkpoint_id"] = scp_client.get_snapshot_checkpoint(vm_id, snap_id)
                    copy_info["request_id"] = req_id
                    vm_original_conf = scp_client.get_snapshot_vmconf(vm_id, snap_id)
                    if backup_info.is_all_disk() == "False":
                        copy_info["vm_conf"] = BackupApi.generate_new_disk_vmconf(vm_original_conf, disk_size_list)
                    else:
                        copy_info["vm_conf"] = vm_original_conf
                    copy_info["az_id"]  = scp_client.get_storage_az(copy_info["vm_conf"]["datastore_id"])
                    group_id = vm_original_conf.get("group_id", "")
                    if group_id:
                        copy_info["group_name"] = scp_client.get_group_name(group_id, copy_info["az_id"])
                    copy_info['disk_num'] = len(increase_cbt_dict)
                    copy_info['disks_id'] = list(increase_cbt_dict.keys())
                    copy_info['cbt_file'] = {}
                    copy_info['copy_path'] = {}
                    copy_info['size_byte'] = {}

                    cur_backup_size = {}
                    cur_backup_size["disk_data_size"] = {}

                    # according to backup resource，generate cbt csv & raw disk copy path
                    for disk_id, vm_changed_areas in copy_info['changed_areas'].items():
                        changed_areas_path = os.path.join(backup_info.cache_path, f"{vm_id}_{disk_id}.csv")
                        backup_copy_path = os.path.join(backup_info.data_path, f"{disk_id}.raw")
                        if os.path.exists(changed_areas_path):
                            os.remove(changed_areas_path)
                        cur_disk_data_size = 0
                        with open(changed_areas_path, 'w', newline='') as csvfile:
                            fieldnames = ['start', 'length']
                            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                            for item in vm_changed_areas:
                                writer.writerow(item)
                                cur_disk_data_size += int(item['length'])
                        size_byte = scp_client.get_vm_disk_size(vm_id, snap_id, disk_id) * 1024 * 1024 * 1024
                        if change_id == 0:
                            if os.path.exists(backup_copy_path):
                                os.remove(backup_copy_path)
                                log.info(f"change to full-backup, remove disk {disk_id} copy before ")
                            with open(backup_copy_path, "wb") as f:
                                f.truncate(size_byte)
                        copy_info['cbt_file'][disk_id] = changed_areas_path
                        copy_info['copy_path'][disk_id] = backup_copy_path
                        copy_info['size_byte'][disk_id] = size_byte

                        # backup compute cur job back size
                        cur_backup_size['disk_data_size'][disk_id] = cur_disk_data_size

                    copy_info['ca_cert'] = ca_cert
                    for disk_id, cbt_file in copy_info['cbt_file'].items():
                        disk_result = scp_client.execute_backup(copy_info, disk_id, copy_info['copy_path'][disk_id], cbt_file)
                        if disk_result is False:
                            raise Exception(f"Failed to backup vm {copy_info['vm_id']} disk {disk_id}.")
                        backup_size += cur_backup_size['disk_data_size'][disk_id]
                        log.info(f"backup completed for vm {copy_info['vm_id']} disk {disk_id} cur_datasize: {backup_size}.")
                        BackupApi.update_backup_progress(SubJobStatusEnum.RUNNING.value, backup_size, BackupErrCode.BACKUP_SUCCESS, backup_info.cache_path)
            exec_overwrite_file(copy_info_path, copy_info)
            BackupApi.report_copy_info(backup_info, copy_info)
            BackupApi.update_backup_progress(SubJobStatusEnum.COMPLETED.value, backup_size, BackupErrCode.BACKUP_SUCCESS, backup_info.cache_path)
            return ExecuteResultEnum.SUCCESS
        except Exception as ex:
            log.exception(f"Error details: {ex}")
            BackupApi.update_backup_progress(SubJobStatusEnum.FAILED.value, backup_size, BackupErrCode.BACKUP_SUCCESS, backup_info.cache_path, err_label)
            return ExecuteResultEnum.INTERNAL_ERROR

    @exter_attack
    def backup_post_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'step 7: execute backup_post_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        try:
            backup_info = BackupPara(req_id, job_id, sub_job_id)
            return ExecuteResultEnum.SUCCESS
        finally:
            backup_info.clean_auth_info()

    @exter_attack
    def report_copy_info(backup_info:BackupPara, copy_info:dict):
        copy_report = backup_info.build_copy_info(copy_info)
        report_copy_info_by_rpc_tool(backup_info.job_id, copy_report)

    @exter_attack
    def backup_post_job_progress(req_id, job_id, sub_id, std_in):
        progress_info = SubJobDetails(taskId=job_id, subTaskId=sub_id, taskStatus=SubJobStatusEnum.COMPLETED.value,
                                      logDetail=[], progress=Progress.PROGRESS_THIRTY,
                                      dataSize=0, speed=0, extendInfo=None)
        output_result_file(req_id, progress_info.dict(by_alias=True))
        return ExecuteResultEnum.SUCCESS

    @exter_attack
    def query_backup_copy(req_id, job_id, sub_id, std_in):
        scp_info = BackupPara(req_id, job_id, sub_id)
        copy_info_path = os.path.join(scp_info.cache_path, f"copy_info_{scp_info.job_id}")
        copy_json = read_param_file(copy_info_path)
        output_result_file(req_id, copy_json)

    @exter_attack
    def abort_job(req_id, job_id, sub_job_id, std_in):
        """
        终止任务
        :return: boolean，True代表终止成功，False代表终止失败
        """
        scp_info = BackupPara(req_id, job_id, sub_job_id)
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
            if 'python3' in cmd and (job_id in cmd and req_id not in cmd):
                children = process.children(recursive=True)
                for child in children:
                    child.kill()
                psutil.wait_procs(children, timeout=5)
                process.terminate()
                log.info(f"backup task has been terminated, job id: {job_id}.")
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
                                                 progress=100,
                                                 logDetail=[],
                                                 taskStatus=SubJobStatusEnum.ABORTED.value))
        log.info(f"Succeed to abort backup job, job id: {job_id}.")
        return True

    def generate_new_disk_vmconf(vm_original_conf, backup_disk_list):
        vm_conf = copy.deepcopy(vm_original_conf)
        disk_conf_list = vm_conf.get("hardware_option", {}).get("disks", [])
        backup_disk_ids = {disk_id for disk_id, _ in backup_disk_list}
        filtered_disks = [
            disk_conf for disk_conf in disk_conf_list
            if disk_conf.get("device_id", "") in backup_disk_ids
        ]
        vm_conf["hardware_option"]["disks"] = filtered_disks
        return vm_conf

    def update_backup_preprogress(task_status, task_errcode, storage_id, storage_threshold, progress_path, pid):
        progress_dict = {}
        progress_dict["status"] = task_status
        progress_dict["error_code"] = task_errcode
        progress_dict["storage_id"] = storage_id
        progress_dict["storage_threshold"] = storage_threshold
        file_name = "BackupPreProgress" + pid
        exec_overwrite_file(os.path.join(progress_path, file_name), progress_dict)