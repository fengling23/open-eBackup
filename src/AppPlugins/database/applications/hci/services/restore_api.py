import csv
import sys
import os
import json
import copy
import time
import psutil
from collections import Counter
from pydantic import BaseModel, Field
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError
from pathlib import Path

from common.exception.common_exception import ErrCodeException

from common.const import ParamConstant, DBLogLevel, ExecuteResultEnum, SubJobStatusEnum, ReportDBLabel
from common.util.exec_utils import exec_overwrite_file
from common.common import exter_attack
from common.common import output_result_file, report_job_details, output_execution_result
from common.common_models import ActionResult, SubJobDetails, LogDetail
from hci.comm.scp_client import SCPAPIClient
from hci.comm.error_code import ErrorCode
from hci.services.restore_para import RestorePara
from hci.services.backup_resource import BackupResourceContext
from hci.logger import log
from hci.comm.utils import trim_object, split_directory
from hci.comm.struct import ActionResponse, Progress, RestoreErrCode, RestoreJobType

class RestoreApi:
    def __init__(self):
        pass

    def is_condition_satisfied(req_id, job_id, sub_id, std_in):
        """
        功能描述: 检查HCI是否满足执行条件
        """
        scp_info = RestorePara(req_id, job_id, sub_id)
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
    def allow_restore_in_local_node(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'start execute allow_restore_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        RestoreApi.is_condition_satisfied(req_id, job_id, sub_job_id, std_in)

    def gen_new_location(Restore_info:RestorePara, scp_client:SCPAPIClient):
        location_info=dict()
        location_info['az_id'] = Restore_info.get_target_az_id()
        location_info['host_id'] = Restore_info.get_target_host_id()

        target_datastore_id = Restore_info.get_target_datastore_id()
        if target_datastore_id is not None:
            location_info['datastore_id'] = target_datastore_id
        else:
            target_datatag_id = Restore_info.get_target_storagetag_id()
            if target_datatag_id is None:
                return None
            location_info['datastore_id'] = scp_client.get_max_free_storage_id(target_datatag_id, Restore_info.get_target_az_id())
        return location_info

    @exter_attack
    def restore_prerequisite(req_id, job_id, sub_job_id, std_in):
        try:
            log.info(f'start execute resotre prepare, jod id: {job_id}.')
            log.info(f"execute restore_prerequisite interface success,job_id:{job_id}")
        except Exception as e:
            log.exception(f"pre-restore found err: {e}") 

    @exter_attack
    def restore_prerequisite_progress(req_id, job_id, sub_id, std_in):
        """
        功能描述：恢复前置任务进度上报
        参数：
        @req_id: 请求ID
        @job_id: 主任务任务ID
        @sub_id: 子任务ID
        返回值：
        """
        log.info(
            f'start execute restore_prerequisite_job_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}.')
        progress = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=Progress.PROGRESS_THIRTY,
                                 taskStatus=SubJobStatusEnum.COMPLETED.value)
        output_result_file(req_id, progress.dict(by_alias=True))

    @exter_attack
    def restore_gen_sub_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'execute restore_gen_sub_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        sub_job_array = []
        scp_info = RestorePara(req_id, job_id, sub_job_id)
        try:
            sub_job = scp_info.get_sub_job()
            sub_job_array.append(sub_job)
            log.info(f"Sub_job arrary!:{sub_job_array}")
            output_result_file(req_id, sub_job_array)
            log.info(f"execute restore gen sub job interface success")
        except Exception as e:
            log.info(f"failed restore gen sub job {str(e)}")
        finally:
            scp_info.clean_auth_info()

    @exter_attack
    def get_file_json_info(file):
        try:
            with open(file, 'r') as file:
                data = json.load(file)
                return data
        except FileNotFoundError:
            log.info(f"not found '{file}'")
            return None
        except json.JSONDecodeError:
            log.info(f"json format error")
            return None
        except Exception as e:
            log.info(f"failed parse file {str(e)}")
            return None

    def update_restore_progress(task_status, task_datasize, task_errcode, progress_path):
        progress_dict = {}
        progress_dict["status"] = task_status
        progress_dict["data_size"] = task_datasize / 1024
        progress_dict["error_code"] = task_errcode
        exec_overwrite_file(os.path.join(progress_path, "RestoreProgress"), progress_dict)

    @exter_attack
    def query_restore_progress(req_id, job_id, sub_job_id, std_in):
        """
        查询备份进度
        :return: boolean,True代表恢复成功,False代表恢复失败
        """
        restore_info = RestorePara(req_id, job_id, sub_job_id)
        progress_file = os.path.join(restore_info.cache_path, "RestoreProgress")
        try:
            progress_info = RestoreApi.get_file_json_info(progress_file)
        except Exception as ex:
            log.error(f"Failed to read progress json file, job id: {job_id}. Exception info: {ex}.")
            return False
        log.info(f"progress info: {progress_info}, job id: {job_id}.")
        if progress_info is None:
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=SubJobStatusEnum.INITIALIZING.value,
                                   progress=Progress.PROGRESS_ZERO, dataSize=0)
            output_result_file(req_id, output.dict(by_alias=True))
            return False

        status = progress_info.get("status", SubJobStatusEnum.RUNNING.value)
        data_size = progress_info.get("data_size", 0)
        if status == SubJobStatusEnum.COMPLETED.value:
            progress = Progress.PROGRESS_HUNDRED
        else:
            progress = Progress.PROGRESS_FORTY
        progress_init = os.path.realpath(os.path.join(restore_info.cache_path, "RestoreStart"))
        
        if status == SubJobStatusEnum.FAILED.value:
            error_code = progress_info.get("error_code", RestoreErrCode.RESTORE_FAILED)
            log_detail = LogDetail(logInfo=ReportDBLabel.RESTORE_SUB_FAILED, logInfoParam=[sub_job_id],
                                   logLevel=DBLogLevel.ERROR.value, logDetail=error_code)
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=status,
                                   progress=progress, logDetail=[log_detail])
        elif not os.path.exists(progress_init):
            Path(progress_init).touch()
            log_detail = LogDetail(logInfo=ReportDBLabel.RESTORE_SUB_START_COPY, logInfoParam=[sub_job_id],
                                   logLevel=DBLogLevel.INFO.value)
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=status,
                                   progress=progress, logDetail=[log_detail], dataSize=data_size)
        else:
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=status,
                                   progress=progress, dataSize=data_size)
        output_result_file(req_id, output.dict(by_alias=True))
        log.info(f"subJobDetails: {output.dict(by_alias=True)}, job id: {job_id}.")
        return True

    def gen_vm_create_param_original_location(copy_info: str, new_vm_name: str, new_net_adapts: list, scp_client:SCPAPIClient):
        copy_info_content = RestoreApi.get_file_json_info(copy_info)
        create_conf = copy.deepcopy(copy_info_content["vm_conf"])
        create_conf["name"] = new_vm_name
        trim_object(create_conf)
        create_conf['az_id'] = scp_client.get_storage_az(create_conf["datastore_id"])
        if "group_id" in create_conf:
            grp_id = create_conf["group_id"]
            grp_name = scp_client.get_group_name(grp_id, create_conf['az_id'])
            if not grp_name:
                create_conf.pop("group_id", None)
        hardware_option = create_conf.get('hardware_option', {})
        disks = hardware_option.get('disks', [])
        for disk in disks:
            disk.pop('disk_type', None)
            log.info(f"config disk {disk} completed")

        net_adapts = hardware_option.get('network_adapters', [])
        for net_adapt in net_adapts:
            for new_adapt in new_net_adapts:
                if net_adapt["vif_id"] == new_adapt["vif_id"]:
                    if "port_id" in new_adapt:
                        net_adapt["port_id"] = new_adapt["port_id"]
                    else:
                        net_adapt.pop("port_id", None)
                    net_adapt["device_id"] = new_adapt["device_id"]
                    net_adapt["connected"] = new_adapt["connected"]
                    net_adapt.pop('mac_address', None)
                    break
        return create_conf

    def gen_vm_create_param_original_location_instant(copy_info: str, new_vm_name: str, new_net_adapts: list, scp_client:SCPAPIClient):
        copy_info_content = RestoreApi.get_file_json_info(copy_info)
        create_conf = copy.deepcopy(copy_info_content["vm_conf"])
        create_conf["name"] = new_vm_name
        trim_object(create_conf)
        create_conf['az_id'] = scp_client.get_storage_az(create_conf["datastore_id"])
        if "group_id" in create_conf:
            grp_id = create_conf["group_id"]
            grp_name = scp_client.get_group_name(grp_id, create_conf['az_id'])
            if not grp_name:
                create_conf.pop("group_id", None)
        hardware_option = create_conf.get('hardware_option', {})
        disks = hardware_option.get('disks', [])
        for disk in disks:
            disk['format_type'] = 'OFF'
            disk.pop('disk_type', None)
            log.info(f"config disk {disk} completed")

        net_adapts = hardware_option.get('network_adapters', [])
        for net_adapt in net_adapts:
            for new_adapt in new_net_adapts:
                if net_adapt["vif_id"] == new_adapt["vif_id"]:
                    if "port_id" in new_adapt:
                        net_adapt["port_id"] = new_adapt["port_id"]
                    else:
                        net_adapt.pop("port_id", None)
                    net_adapt["device_id"] = new_adapt["device_id"]
                    net_adapt["connected"] = new_adapt["connected"]
                    net_adapt.pop('mac_address', None)
                    break
        return create_conf

    def gen_vm_create_param_new_location(copy_info: str, new_vm_name: str, new_net_adapts: list, location_info: dict, scp_client:SCPAPIClient):
        copy_info_content = RestoreApi.get_file_json_info(copy_info)
        create_conf = copy.deepcopy(copy_info_content["vm_conf"])
        create_conf["name"] = new_vm_name
        trim_object(create_conf)
        create_conf['az_id'] = location_info["az_id"]
        if "group_id" in create_conf:
            grp_id = create_conf["group_id"]
            grp_name = scp_client.get_group_name(grp_id, create_conf['az_id'])
            if not grp_name:
                create_conf.pop("group_id", None)

        if location_info["host_id"] is not None:
            create_conf['host_id'] = location_info["host_id"]
        create_conf['datastore_id'] = location_info["datastore_id"]
        hardware_option = create_conf.get('hardware_option', {})
        disks = hardware_option.get('disks', [])
        for disk in disks:
            disk.pop('disk_type', None)
            log.info(f"config disk {disk} completed")

        net_adapts = hardware_option.get('network_adapters', [])
        log.info(f"config new net-adapter {new_net_adapts} ")
        for net_adapt in net_adapts:
            for new_adapt in new_net_adapts:
                if net_adapt["vif_id"] == new_adapt["vif_id"]:
                    if "port_id" in new_adapt:
                        net_adapt["port_id"] = new_adapt["port_id"]
                    else:
                        net_adapt.pop("port_id", None)
                    net_adapt["device_id"] = new_adapt["device_id"]
                    net_adapt["connected"] = new_adapt["connected"]
                    net_adapt.pop('mac_address', None)
                    break
        cdroms = hardware_option.get("cdroms", None)
        if cdroms is not None:
            for cd in cdroms:
                cd.pop("drive", None)
        create_conf.pop("compatibility_version", None)
        return create_conf

    def gen_vm_create_param_new_location_instant(copy_info: str, new_vm_name: str, new_net_adapts: list, location_info: dict, scp_client:SCPAPIClient):
        copy_info_content = RestoreApi.get_file_json_info(copy_info)
        create_conf = copy.deepcopy(copy_info_content["vm_conf"])
        create_conf["name"] = new_vm_name
        trim_object(create_conf)
        create_conf['az_id'] = location_info["az_id"]
        if "group_id" in create_conf:
            grp_id = create_conf["group_id"]
            grp_name = scp_client.get_group_name(grp_id, create_conf['az_id'])
            if not grp_name:
                create_conf.pop("group_id", None)

        if location_info["host_id"] is not None:
            create_conf['host_id'] = location_info["host_id"]
        create_conf['datastore_id'] = location_info["datastore_id"]
        hardware_option = create_conf.get('hardware_option', {})
        disks = hardware_option.get('disks', [])
        for disk in disks:
            disk['format_type'] = 'OFF'
            disk.pop('disk_type', None)
            log.info(f"config disk {disk} completed")

        net_adapts = hardware_option.get('network_adapters', [])
        log.info(f"config new net-adapter {new_net_adapts} ")
        for net_adapt in net_adapts:
            for new_adapt in new_net_adapts:
                if net_adapt["vif_id"] == new_adapt["vif_id"]:
                    if "port_id" in new_adapt:
                        net_adapt["port_id"] = new_adapt["port_id"]
                    else:
                        net_adapt.pop("port_id", None)
                    net_adapt["device_id"] = new_adapt["device_id"]
                    net_adapt["connected"] = new_adapt["connected"]
                    net_adapt.pop('mac_address', None)
                    break
        hardware_option.pop("cdroms")
        create_conf.pop("compatibility_version")
        return create_conf

    def get_disk_size_from_copy(copy_info: str, disk_id):
        copy_info_content = RestoreApi.get_file_json_info(copy_info)
        create_conf = copy.deepcopy(copy_info_content["vm_conf"])
        hardware_option = create_conf.get('hardware_option', {})
        disks = hardware_option.get('disks', [])
        for disk in disks:
            if disk["device_id"] == disk_id:
                return disk["size_gb"]
        return 0

    def get_disk_data_size_from_copy(copy_info: str, disk_id):
        copy_info_content = RestoreApi.get_file_json_info(copy_info)
        disk_data_size = copy.deepcopy(copy_info_content["disk_data_size"])
        for id_, data_size in disk_data_size.items():
            if id_ == disk_id:
                return data_size
        return 0

    def get_diskid_from_cbt(cbt_file):
        file_name = Path(cbt_file).name
        name_without_suffix = file_name.split(".")[0]
        return name_without_suffix.split("_")[-1]

    def restore(req_id, job_id, sub_job_id, std_in):
        Restore_info = RestorePara(req_id, job_id, sub_job_id)
        if Restore_info.get_restore_type() == RestoreJobType.NORMAL_RESTORE:
            RestoreApi.restore_vm(req_id, job_id, sub_job_id, Restore_info)
        elif Restore_info.get_restore_type() == RestoreJobType.INSTANT_RESTORE:
            RestoreApi.restore_instant(req_id, job_id, sub_job_id, Restore_info)
        elif Restore_info.get_restore_type() == RestoreJobType.FINE_GRAINED_RESTORE:
            RestoreApi.restore_disk(req_id, job_id, sub_job_id, Restore_info)

    def restore_instant(req_id, job_id, sub_job_id, Restore_info:RestorePara):
        RestoreApi.update_restore_progress(SubJobStatusEnum.RUNNING.value, 0, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
        auth_info = Restore_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        new_vm_id = None
        storage_id = None
        restore_size = 0
        try:
            # add ip whitelist
            #ips = scp_client.list_hosts_ips()
            #ubc_add_whitelist(job_id, ips, Restore_info.cache_path)

            # create new_vm with vm config
            new_vm_name = Restore_info.get_new_vm_name()
            if new_vm_name is None:
                raise Exception(f"vm name is None, please check the input param.")

            copy_vm_id = Restore_info.get_copy_vm_id()
            if copy_vm_id is None:
                raise Exception(f"vm id is None, please check the input param.")

            net_adapts_config = Restore_info.get_net_adapts_config()
            if net_adapts_config is None:
                raise Exception(f"net adapt is None, please check the input param.")

            # get backup meta file
            copy_info = Restore_info.get_copy_info_files()
            log.info(f"copy info: {copy_info}")
            copy_info_content = RestoreApi.get_file_json_info(copy_info)
            if copy_info_content.get("encrypt_status", False) is True:
                raise Exception(f"copy of vm {copy_vm_id} not support recover to new vm and new cluster.")

            create_param = {}
            if Restore_info.is_recover_original_location() is True:
                create_param = RestoreApi.gen_vm_create_param_original_location_instant(copy_info, new_vm_name, net_adapts_config, scp_client)
            else:
                new_location = RestoreApi.gen_new_location(Restore_info, scp_client)
                create_param = RestoreApi.gen_vm_create_param_new_location_instant(copy_info, new_vm_name, net_adapts_config, new_location, scp_client)
            log.info(f"recover with vm config : {create_param}.")

            az_id = create_param.get("az_id", None)
            if not az_id:
                raise Exception(f" new vm {new_vm_name} az not config , restore instant failed.")

            new_vm_id = scp_client.create_vm_with_config(create_param)
            if not new_vm_id:
                raise Exception(f"create new vm {new_vm_name} failed.")
            log.info((f"create new vm {new_vm_name} succeed, vm id: {new_vm_id}."))

            #attach nfs
            instant_path_tuple = split_directory(Restore_info.data_remote_path)
            instant_hosts = Restore_info.data_remote_host
            storage_name = "nfs-" + Restore_info.data_remote_name
            add_nfs_result = True
            cluster_id = scp_client.get_cluster_id(az_id)
            if not cluster_id:
                raise Exception(f"get az {az_id} cluster id failed, restore instant failed.")
            for instant_host in instant_hosts:
                add_nfs_result = scp_client.add_nfs_storage(storage_name, instant_host, instant_path_tuple[0], cluster_id)
                if add_nfs_result is not True:
                    log.warning(f"add nfs storage:{instant_host}:{instant_path_tuple[0]} failed, try another remote.")
                else:
                    log.info(f"add nfs storage:{instant_host}:{instant_path_tuple[0]} succeed.")
                    break
            if add_nfs_result is not True:
                raise Exception(f"add nfs storage:{instant_hosts} path {instant_path_tuple[0]} failed.")

            try_times = 0
            storage_id = scp_client.get_storage_id(storage_name)
            while not storage_id:
                time.sleep(5)
                try_times += 1
                log.info(f"get storage {storage_name} storage id none, start retry {try_times}.")
                storage_id = scp_client.get_storage_id(storage_name)
                if try_times == 10:
                    break
            if not storage_id:
                raise Exception(f"can not get nfs storage id:{instant_host}:{instant_path_tuple}, restore instant failed.") 

            # change new vm disk base file
            full_cbt_list = Restore_info.get_full_cbt_files()
            disks_list = list()
            for cbt_file in full_cbt_list:
                disk_id = RestoreApi.get_diskid_from_cbt(cbt_file)
                copy_file = f"{instant_path_tuple[1]}/{disk_id}.raw"
                data_size_bytes = RestoreApi.get_disk_data_size_from_copy(copy_info, disk_id)
                if data_size_bytes == 0:
                    log.info((f"vm {new_vm_name} disk {disk_id} data size is zero, no need restore."))
                    continue
                disk = dict()
                disk["disk_id"] = disk_id
                disk["datastore_id"] = storage_id
                disk["path"] = copy_file
                disks_list.append(disk)
                restore_size += data_size_bytes
                log.info(f"generate disk info for instant restore vm {new_vm_id} disk {disk_id} cur_datasize: {restore_size}.")
            result = scp_client.rebase_backing_file(new_vm_id, disks_list)
            if result is False:
                raise Exception(f"Failed to rebase vm {new_vm_id} disk {disks_list}.")

            result = scp_client.merge_backup_data(new_vm_id)
            if result is False:
                raise Exception(f"Failed to merge vm {new_vm_id} data.")

            if Restore_info.is_power_on_vm() is True:
                scp_client.power_on_vm(new_vm_id)
            while True:
                result = scp_client.get_instant_vm(new_vm_id)
                if result != "1":
                    break
            RestoreApi.update_restore_progress(SubJobStatusEnum.COMPLETED.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
            restore_result =  ExecuteResultEnum.SUCCESS
        except Exception as ex:
            log.exception(f"Error details: {ex}")
            if new_vm_id:
                scp_client.delete_vm(new_vm_id)
            RestoreApi.update_restore_progress(SubJobStatusEnum.FAILED.value, 0, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
            restore_result = ExecuteResultEnum.INTERNAL_ERROR
        finally:
            if storage_id:
                scp_client.del_nfs_storage(storage_id, cluster_id)
            return restore_result

    def restore_disk(req_id, job_id, sub_job_id, Restore_info:RestorePara):
        auth_info = Restore_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        restore_size = 0
        add_disk_result = False
        add_disk_num = 0
        old_disk_list = None
        task_failed_err = RestoreErrCode.RESTORE_FAILED
        RestoreApi.update_restore_progress(SubJobStatusEnum.RUNNING.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
        try:
            target_vm_id = Restore_info.get_target_vm_id()
            if target_vm_id is None:
                raise Exception(f"vm id is None, please check the input param.")

            target_storage_id, _ = scp_client.get_vm_storage_id(target_vm_id)
            if not target_storage_id:
                raise Exception(f"storage info of vm {target_vm_id} is None, please check the input param.")

            target_az_id = scp_client.get_storage_az(target_storage_id)
            if not target_az_id:
                raise Exception(f"az info of vm {target_vm_id} data storage {target_storage_id} is None, please check the input param.")

            copy_info = Restore_info.get_copy_info_files()
            copy_info_content = RestoreApi.get_file_json_info(copy_info)
            if copy_info_content.get("encrypt_status", False) is True:
                if target_vm_id != copy_info_content.get("vm_id", 0) or copy_info_content.get("az_id", 0) != target_az_id:
                    log.error(f"copy vm{copy_info_content.get('vm_id', 0)}, target vm {target_vm_id}, copy az {copy_info_content.get('az_id', 0)}, target az {target_az_id}")
                    raise Exception(f"copy of vm {target_vm_id} not support recover to new vm and new cluster.")

            cur_vm_info = scp_client.list_vm_info(target_vm_id)
            vm_status = cur_vm_info.get("status", None)
            abandon_list = ["lost", "clone", "backup", "recovery", "run_backup", "deleting", "snapshotting", "creating", 
                            "migrate", "deriving","tpl_updating", "tpl_moving", "tpl_syncing", "paused_io_error", "overdue"]
            if vm_status is None or vm_status in abandon_list:
                task_failed_err = RestoreErrCode.RESTORE_VM_STATUS_ERR
                raise Exception(f"vm:{target_vm_id} status {vm_status}, not support restore disk.")

            result = scp_client.get_instant_vm(target_vm_id)
            if result == "1":
                raise Exception(f"vm:{target_vm_id} is instant vm, not support restore disk.")

            copy_vm_id = Restore_info.get_copy_vm_id()
            if copy_vm_id is None:
                raise Exception(f"vm id is None, please check the input param.")

            if scp_client.get_vm_power_status(target_vm_id) != "stopped" and scp_client.get_vm_power_status(target_vm_id) != "stoping":
                if scp_client.power_off_vm(target_vm_id) is False:
                    raise Exception(f"Failed to power off vm {target_vm_id} , can not restore, please power off vm manually")

            # get volume list
            restore_volume_list = Restore_info.get_restore_volume_infos()
            vm_info = scp_client.list_vm_info(target_vm_id)
            if not vm_info:
                raise Exception(f"Failed to get vm {target_vm_id} info , restore failed")
            old_disks = vm_info.get("disks", [])
            old_disk_list = [
                {k: v for k, v in disk.items() if k != "storage_name"}
                for disk in old_disks
            ]
            add_disk_result, add_disk_num = scp_client.add_vm_disk(target_vm_id, old_disk_list, restore_volume_list)
            if add_disk_result is False:
                raise Exception(f"update vm {target_vm_id} disk conf failed. diks info : {restore_volume_list}") 

            #get backup meta file
            
            with BackupResourceContext(scp_client, target_vm_id, 'RESTORE'):
                for restore_volume in restore_volume_list:
                    source_disk_id = restore_volume["sourceDisk"]
                    target_disk_id = restore_volume["targetDisk"]
                    copy_file = Restore_info.get_copy_file(source_disk_id)
                    cbt_file = Restore_info.get_full_cbt_file(copy_vm_id, source_disk_id)
                    data_size_bytes = RestoreApi.get_disk_data_size_from_copy(copy_info, source_disk_id)
                    if data_size_bytes == 0:
                        log.info((f"vm {target_vm_id} disk {target_disk_id} data size is zero, no need restore."))
                        continue
                    # exec restore disk
                    disk_result = scp_client.execute_restore(target_vm_id, target_disk_id, copy_file, cbt_file)
                    if disk_result is False:
                        raise Exception(f"Failed to resotore vm {target_vm_id} disk {target_disk_id}, exec restore cmd failed.")
                    restore_size += data_size_bytes
                    log.info(f"restore completed for vm {target_vm_id} disk {target_disk_id} cur_datasize: {restore_size}.")
                    RestoreApi.update_restore_progress(SubJobStatusEnum.RUNNING.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)

            if Restore_info.is_power_on_vm() is True:
                scp_client.power_on_vm(target_vm_id)
            RestoreApi.update_restore_progress(SubJobStatusEnum.COMPLETED.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
            return ExecuteResultEnum.SUCCESS
        except Exception as ex:
            log.exception(f"Error details: {ex}")
            # restore to old disk list
            if add_disk_num != 0:
                scp_client.update_vm_disk(target_vm_id, old_disk_list) 
            RestoreApi.update_restore_progress(SubJobStatusEnum.FAILED.value, restore_size, task_failed_err, Restore_info.cache_path)
            return ExecuteResultEnum.INTERNAL_ERROR

    def restore_vm(req_id, job_id, sub_job_id, Restore_info:RestorePara):
        auth_info = Restore_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        restore_size = 0
        new_vm_id = None
        RestoreApi.update_restore_progress(SubJobStatusEnum.RUNNING.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
        try:
            new_vm_name = Restore_info.get_new_vm_name()
            if new_vm_name is None:
                raise Exception(f"vm name is None, please check the input param.")

            copy_vm_id = Restore_info.get_copy_vm_id()
            if copy_vm_id is None:
                raise Exception(f"vm id is None, please check the input param.")

            net_adapts_config = Restore_info.get_net_adapts_config()
            if net_adapts_config is None:
                raise Exception(f"net adapt is None, please check the input param.")

            #get backup meta file
            copy_info = Restore_info.get_copy_info_files()
            full_cbt_list = Restore_info.get_full_cbt_files()
            log.info(f"copy info: {copy_info}, full cbt: {full_cbt_list}.")
            copy_info_content = RestoreApi.get_file_json_info(copy_info)
            if copy_info_content.get("encrypt_status", False) is True:
                raise Exception(f"copy of vm {copy_vm_id} not support recover to new vm and new cluster.")

            create_param = {}
            if Restore_info.is_recover_original_location() is True:
                create_param = RestoreApi.gen_vm_create_param_original_location(copy_info, new_vm_name, net_adapts_config, scp_client)
            else:
                new_location = RestoreApi.gen_new_location(Restore_info, scp_client)
                create_param = RestoreApi.gen_vm_create_param_new_location(copy_info, new_vm_name, net_adapts_config, new_location, scp_client)
            log.info(f"recover with vm config : {create_param}.")

            new_vm_id = scp_client.create_vm_with_config(create_param)
            if new_vm_id is None:
                raise Exception(f"create new vm {new_vm_name} failed.")
            log.info((f"create new vm {new_vm_name} succeed, vm id: {new_vm_id}."))

            with BackupResourceContext(scp_client, new_vm_id, 'RESTORE'):
                for cbt_file in full_cbt_list:
                    disk_id = RestoreApi.get_diskid_from_cbt(cbt_file)
                    copy_file = Restore_info.get_copy_file(disk_id)
                    data_size_bytes = RestoreApi.get_disk_data_size_from_copy(copy_info, disk_id)
                    if data_size_bytes == 0:
                        log.info((f"vm {new_vm_name} disk {disk_id} data size is zero, no need restore."))
                        continue
                    # exec restore disk
                    disk_result = scp_client.execute_restore(new_vm_id, disk_id, copy_file, cbt_file)
                    if disk_result is False:
                        raise Exception(f"Failed to resotore vm {new_vm_id} disk {disk_id}, exec restore cmd failed.")
                    restore_size += data_size_bytes
                    log.info(f"restore completed for vm {new_vm_id} disk {disk_id} cur_datasize: {restore_size}.")
                    RestoreApi.update_restore_progress(SubJobStatusEnum.RUNNING.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)

            if Restore_info.is_power_on_vm() is True:
                scp_client.power_on_vm(new_vm_id)
            RestoreApi.update_restore_progress(SubJobStatusEnum.COMPLETED.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
            return ExecuteResultEnum.SUCCESS
        except Exception as ex:
            log.exception(f"Error details: {ex}")
            if new_vm_id is not None:
                scp_client.delete_vm(new_vm_id)
            RestoreApi.update_restore_progress(SubJobStatusEnum.FAILED.value, restore_size, RestoreErrCode.RESTORE_SUCCESS, Restore_info.cache_path)
            return ExecuteResultEnum.INTERNAL_ERROR

    @exter_attack
    def restore_post_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'execute restore_post_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        try:
            restore_info = RestorePara(req_id, job_id, sub_job_id)

            log.info(f"execute restore_post_job success")
            return ExecuteResultEnum.SUCCESS
        finally:
            restore_info.clean_auth_info()

    @exter_attack
    def restore_post_job_progress(req_id, job_id, sub_id, std_in):
        progress_info = SubJobDetails(taskId=job_id, subTaskId=sub_id, taskStatus=SubJobStatusEnum.COMPLETED.value,
                                      logDetail=[], progress=Progress.PROGRESS_THIRTY,
                                      dataSize=0, speed=0, extendInfo=None)
        output_result_file(req_id, progress_info.dict(by_alias=True))
        return ExecuteResultEnum.SUCCESS