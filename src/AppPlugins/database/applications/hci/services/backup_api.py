import csv
import sys
import os
import json
import pathlib
import psutil
from pydantic import BaseModel, Field
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError

from common.exception.common_exception import ErrCodeException

from common.const import ParamConstant, DBLogLevel, ExecuteResultEnum, SubJobStatusEnum, ReportDBLabel
from common.util.exec_utils import exec_overwrite_file
from common.common import exter_attack
from common.common import output_result_file, report_job_details, output_execution_result
from common.common_models import ActionResult, SubJobDetails, LogDetail
from hci.comm.scp_client import SCPAPIClient
from hci.comm.error_code import ErrorCode
from hci.services.backup_para import BackupPara
from hci.services.backup_resource import BackupResourceContext, SnapshotContext
from hci.logger import log
from hci.comm.utils import read_param_file
from hci.comm.struct import ActionResponse, Progress

class BackupApi:
    def __init__(self):
        pass

    def check_connect_status(req_id, job_id, sub_id, std_in):
        """
        功能描述: 检查HCI项目连通性
        """
        log.info("start action: check_connect_status!!!")
        scp_info = BackupPara(req_id, job_id, sub_id)
        auth_info = scp_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info) 
        result_path = os.path.join(ParamConstant.RESULT_PATH, f"result{req_id}")

        try:
            body_err_code = ExecuteResultEnum.SUCCESS.value
            err_code = ExecuteResultEnum.SUCCESS.value
            err_msg = "Check connection success!"
            if not scp_client.get_public_key():
                err_code = ExecuteResultEnum.INTERNAL_ERROR
                body_err_code = ExecuteResultEnum.INTERNAL_ERROR
                err_msg = "Check connection failed!"
                return
            log.info(f"Action check_connect_status completed req:{req_id}.")
        except ErrCodeException as err:
            body_err_code = err.error_code
            err_code = err.error_code
            err_msg = err.error_message
            log.error(f"Action check_connect_status ErrCodeException failed.{err}")
        except HTTPError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action check_connect_status HTTPError failed."
            log.error(f"Action check_connect_status HTTPError failed.{err}")
        except MaxRetryError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action check_connect_status MaxRetryError failed."
            log.error(f"Action check_connect_status MaxRetryError failed.{err}")
        except Exception as e:
            body_err_code = ErrorCode.OPERATION_FAILED
            err_code = ErrorCode.OPERATION_FAILED
            err_msg = f"Action check_connect_status unknown error:{e}"
            log.error(f"Action check_connect_status unknown error:{e}")
        finally:
            exec_overwrite_file(result_path, {"code": err_code, "bodyErr": body_err_code, "message": err_msg})
            scp_info.clean_auth_info()

    @exter_attack
    def allow_backup_in_local_node(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 1: execute allow_backup_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        BackupApi.check_connect_status(req_id, job_id, sub_job_id, std_in)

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
        log.info(f"execute backup_prerequisite interface success,job_id:{job_id}")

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
        progress = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=Progress.PROGRESS_THIRTY,
                                 taskStatus=SubJobStatusEnum.COMPLETED.value)
        output_result_file(req_id, progress.dict(by_alias=True))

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
    def backup(req_id, job_id, sub_job_id, std_in):
        backup_info = BackupPara(req_id, job_id, sub_job_id)
        auth_info = backup_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        copy_info = {}
        backup_size = 0
        try:
            vm_id = backup_info.get_backup_vmid()
            if vm_id is None:
                raise Exception(f"vm_id is None, please check the input param.")
            copy_info_path = os.path.join(backup_info.data_path, f"copy_info_{vm_id}")
            if backup_info.is_full_backup():
                last_chg_id = 0
            elif backup_info.is_incr_backup():
                raise Exception(f"not support incr backup {vm_id}.")
                #last_back_info = 
                #last_chg_id = backup_info.get_presnap_change_id()

            # enable cbt
            if scp_client.query_cbt_status(vm_id) is False:
                if scp_client.update_cbt(vm_id, "enable") is False:
                    raise Exception(f"Failed to open CBT for VM {vm_id}.")
            log.info(f"cbt enable successfully for VM {vm_id}.")

            # create snapshot
            disk_size_list = None
            with SnapshotContext(scp_client, vm_id) as snap_id:
                disk_list = backup_info.get_disk_list()
                if backup_info.is_all_disk == "False":
                    for disk_id in disk_list:
                        disk_size = scp_client.get_vm_disk_size(vm_id, snap_id, disk_id)
                        disk_size_list.append((disk_id, disk_size))

                # get changed areas for vm
                cbt_dict = scp_client.get_snapshot_cbt(snap_id, vm_id, disk_size_list, last_chg_id)
                if cbt_dict is None:
                    raise Exception(f"Failed to retrieve changed areas for VM {vm_id}, snapshot {snap_id}.")
                log.info(f"cbt success for VM {vm_id} with snapshot {snap_id}: {cbt_dict}")

                # generate backup resource info
                copy_info["vm_id"] = vm_id
                copy_info["snap_id"] = snap_id
                copy_info["changed_areas"] = cbt_dict
                copy_info["backup_time"] = scp_client.get_snapshot_time(vm_id, snap_id)
                copy_info["boot_disk"] = scp_client.get_snapshot_bootdisk(vm_id, snap_id)
                copy_info["checkpoint_id"] = scp_client.get_snapshot_checkpoint(vm_id, snap_id)
                copy_info["request_id"] = req_id
                copy_info["vm_conf"] = scp_client.get_snapshot_vmconf(vm_id, snap_id)
                copy_info['disk_num'] = len(cbt_dict)
                copy_info['disks_id'] = list(cbt_dict.keys())
                copy_info['cbt_file'] = {}
                copy_info['copy_path'] = {}
                copy_info['size_byte'] = {}
                log.info(f"data repo: {backup_info.data_path}, cach repo: {backup_info.cache_path}, meta repo: {backup_info.meta_path}")

                # according to backup resource，generate cbt csv & raw disk copy path
                for disk_id, vm_changed_areas in copy_info['changed_areas'].items():
                    changed_areas_path = os.path.join(backup_info.cache_path, f"{vm_id}_{disk_id}.csv")
                    backup_copy_path = os.path.join(backup_info.data_path, f"{vm_id}_{disk_id}.raw")
                    with open(changed_areas_path, 'w', newline='') as csvfile:
                        fieldnames = ['start', 'length']
                        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                        for item in vm_changed_areas:
                            writer.writerow(item)
                    size_byte = scp_client.get_vm_disk_size(vm_id, snap_id, disk_id) * 1024 * 1024 * 1024
                    with open(backup_copy_path, "wb") as f:
                        f.truncate(size_byte)
                    copy_info['cbt_file'][disk_id] = changed_areas_path
                    copy_info['copy_path'][disk_id] = backup_copy_path
                    copy_info['size_byte'][disk_id] = size_byte

                # according to copy_info generate scp copy_info and execute backup for disk
                with BackupResourceContext(scp_client, copy_info['vm_id'], "BACKUP") as ca_cert:
                    copy_info['ca_cert'] = ca_cert
                    for disk_id, cbt_file in copy_info['cbt_file'].items():
                        disk_result = scp_client.execute_backup(copy_info, disk_id, copy_info['copy_path'][disk_id], cbt_file)
                        if disk_result is False:
                            raise Exception(f"Failed to backup VM {copy_info['vm_id']} disk {disk_id}.")
                        backup_size += copy_info['size_byte'][disk_id]
                        log.info(f"Backup completed for VM {copy_info['vm_id']} disk {disk_id} cur_datasize: {backup_size}.")

            #scp_client.update_cbt(vm_id, "disable")
            log_detail = LogDetail(logInfo=ReportDBLabel.SUB_JOB_SUCCESS,
                                   logInfoParam=[sub_job_id], logLevel=DBLogLevel.INFO)
            progress_info = SubJobDetails(taskId=job_id, subTaskId=sub_job_id,
                                        progress=Progress.PROGRESS_FORTY,
                                        logDetail=[log_detail],
                                        dataSize = (backup_size / 1024),
                                        taskStatus=SubJobStatusEnum.COMPLETED.value,
                                        extend_info = copy_info)
            report_job_details(req_id, progress_info)
            exec_overwrite_file(copy_info_path, copy_info)
            output_result_file(req_id, progress_info.dict(by_alias=True))
            return ExecuteResultEnum.SUCCESS
        except Exception as ex:
            log.error(f"Error details: {ex}")
            log_detail = LogDetail(logInfo=ReportDBLabel.BACKUP_SUB_FAILED,
                                   logInfoParam=[sub_job_id], logLevel=DBLogLevel.ERROR)
            report_job_details(req_id,
                               SubJobDetails(taskId=job_id,
                                             subTaskId=sub_job_id,
                                             progress=0,
                                             logDetail=[log_detail],
                                             taskStatus=SubJobStatusEnum.FAILED.value))
            return ExecuteResultEnum.INTERNAL_ERROR

    @exter_attack
    def backup_post_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 7: execute backup_post_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        scp_info = BackupPara(req_id, job_id, sub_job_id)
        try:
            output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))
            log.info(f"Step 7: execute backup_post_job interface success")
            return ExecuteResultEnum.SUCCESS
        finally:
            scp_info.clean_auth_info()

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
        终止备份任务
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