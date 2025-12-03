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
from common.common import output_result_file
from common.common_models import ActionResult, SubJobDetails, LogDetail
from hci.comm.scp_client import SCPAPIClient
from hci.comm.error_code import ErrorCode
from hci.services.livemount_para import LivemountPara
from hci.services.cancel_livemount_para import CancelLivemountPara
from hci.logger import log
from hci.comm.utils import trim_object, split_directory
from hci.comm.struct import Progress, LivemountErrCode

class LivemountApi:
    def __init__(self):
        pass

    def is_condition_satisfied(req_id, job_id, sub_id, std_in):
        """
        功能描述: 检查HCI是否满足执行条件
        """
        scp_info = LivemountPara(req_id, job_id, sub_id)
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
    def allow_livemount_in_local_node(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'start execute allow_restore_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        LivemountApi.is_condition_satisfied(req_id, job_id, sub_job_id, std_in)

    def gen_new_location(Livemount_info:LivemountPara, scp_client:SCPAPIClient):
        location_info=dict()
        location_info['az_id'] = Livemount_info.get_livemount_az_id()
        location_info['host_id'] = Livemount_info.get_livemount_host_id()
        location_info['datastore_id'] = scp_client.get_max_free_storage_with_az(Livemount_info.get_livemount_az_id())
        log.info(f"new location: {location_info['az_id']}, {location_info['host_id']}, {location_info['datastore_id']}")
        return location_info

    @exter_attack
    def livemount_prerequisite(req_id, job_id, sub_job_id, std_in):
        try:
            log.info(f'start execute resotre prepare, jod id: {job_id}.')
            log.info(f"execute restore_prerequisite interface success,job_id:{job_id}")
        except Exception as e:
            log.exception(f"pre-restore found err: {e}") 

    @exter_attack
    def livemount_prerequisite_progress(req_id, job_id, sub_id, std_in):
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
    def livemount_gen_sub_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'execute restore_gen_sub_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        sub_job_array = []
        scp_info = LivemountPara(req_id, job_id, sub_job_id)
        try:
            sub_job = scp_info.get_sub_job()
            sub_job_array.append(sub_job)
            log.info(f"Sub_job arrary!:{sub_job_array}")
            output_result_file(req_id, sub_job_array)
            log.info(f"execute livemount job interface success")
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

    def update_livemount_progress(task_status, task_datasize, task_errcode, progress_path):
        progress_dict = {}
        progress_dict["status"] = task_status
        progress_dict["data_size"] = task_datasize / 1024
        progress_dict["error_code"] = task_errcode
        exec_overwrite_file(os.path.join(progress_path, "LivemountProgress"), progress_dict)

    @exter_attack
    def query_livemount_progress(req_id, job_id, sub_job_id, std_in):
        """
        查询备份进度
        :return: boolean,True代表恢复成功,False代表恢复失败
        """
        restore_info = LivemountPara(req_id, job_id, sub_job_id)
        progress_file = os.path.join(restore_info.cache_path, "LivemountProgress")
        try:
            progress_info = LivemountApi.get_file_json_info(progress_file)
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
        progress_init = os.path.realpath(os.path.join(restore_info.cache_path, "LivemountStart"))
        
        if status == SubJobStatusEnum.FAILED.value:
            error_code = progress_info.get("error_code", LivemountErrCode.LIVEMOUNT_FAILED)
            log_detail = LogDetail(logInfo=ReportDBLabel.SUB_JOB_FALIED, logInfoParam=[sub_job_id],
                                   logLevel=DBLogLevel.ERROR.value, logDetail=error_code)
            output = SubJobDetails(taskId=job_id, subTaskId=sub_job_id, taskStatus=status,
                                   progress=progress, logDetail=[log_detail])
        elif not os.path.exists(progress_init):
            Path(progress_init).touch()
            log_detail = LogDetail(logInfo=ReportDBLabel.SUB_JOB_RUNNING, logInfoParam=[sub_job_id],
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
        copy_info_content = LivemountApi.get_file_json_info(copy_info)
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
        copy_info_content = LivemountApi.get_file_json_info(copy_info)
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
        else:
            create_conf.pop('host_id', None)
        create_conf['datastore_id'] = location_info["datastore_id"]
        hardware_option = create_conf.get('hardware_option', {})
        disks = hardware_option.get('disks', [])
        for disk in disks:
            disk['format_type'] = 'OFF'
            disk.pop('disk_type', None)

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
        cdroms = hardware_option.get("cdroms", None)
        if cdroms is not None:
            for cd in cdroms:
                cd.pop("drive", None)
        create_conf.pop("compatibility_version", None)
        return create_conf

    def get_disk_size_from_copy(copy_info: str, disk_id):
        copy_info_content = LivemountApi.get_file_json_info(copy_info)
        create_conf = copy.deepcopy(copy_info_content["vm_conf"])
        hardware_option = create_conf.get('hardware_option', {})
        disks = hardware_option.get('disks', [])
        for disk in disks:
            if disk["device_id"] == disk_id:
                return disk["size_gb"]
        return 0

    def get_disk_data_size_from_copy(copy_info: str, disk_id):
        copy_info_content = LivemountApi.get_file_json_info(copy_info)
        disk_data_size = copy.deepcopy(copy_info_content["disk_data_size"])
        for id_, data_size in disk_data_size.items():
            if id_ == disk_id:
                return data_size
        return 0

    def get_diskid_from_cbt(cbt_file):
        file_name = Path(cbt_file).name
        name_without_suffix = file_name.split(".")[0]
        return name_without_suffix.split("_")[-1]

    def livemount(req_id, job_id, sub_job_id, std_in):
        Livemount_info = LivemountPara(req_id, job_id, sub_job_id)
        LivemountApi.livemount_vm(req_id, job_id, sub_job_id, Livemount_info)

    def livemount_vm(req_id, job_id, sub_job_id, Livemount_info:LivemountPara):
        LivemountApi.update_livemount_progress(SubJobStatusEnum.RUNNING.value, 0, LivemountErrCode.LIVEMOUNT_SUCCESS, Livemount_info.cache_path)
        auth_info = Livemount_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        new_vm_id = None
        storage_id = None
        livemount_size = 0
        try:
            # create new_vm with vm config
            new_vm_name = Livemount_info.get_new_vm_name()
            if new_vm_name is None:
                raise Exception(f"vm name is None, please check the input param.")

            copy_vm_id = Livemount_info.get_copy_vm_id()
            if copy_vm_id is None:
                raise Exception(f"vm id is None, please check the input param.")

            net_adapts_config = Livemount_info.get_net_adapts_config()
            if net_adapts_config is None:
                raise Exception(f"net adapt is None, please check the input param.")

            # get backup meta file
            copy_info = Livemount_info.get_copy_info_files()
            log.info(f"copy info: {copy_info}")
            copy_info_content = LivemountApi.get_file_json_info(copy_info)
            if copy_info_content.get("encrypt_status", False) is True:
                raise Exception(f"copy of vm {copy_vm_id} not support livemount to new vm and new cluster.")

            create_param = {}
            if Livemount_info.is_recover_original_location() is True:
                create_param = LivemountApi.gen_vm_create_param_original_location(copy_info, new_vm_name, net_adapts_config, scp_client)
            else:
                new_location = LivemountApi.gen_new_location(Livemount_info, scp_client)
                create_param = LivemountApi.gen_vm_create_param_new_location(copy_info, new_vm_name, net_adapts_config, new_location, scp_client)
            log.info(f"recover with vm config : {create_param}.")

            az_id = create_param.get("az_id", None)
            if not az_id:
                raise Exception(f" new vm {new_vm_name} az not config , livemount failed.")

            new_vm_id = scp_client.create_vm_with_config(create_param)
            if not new_vm_id:
                raise Exception(f"create new vm {new_vm_name} failed.")
            log.info((f"create new vm {new_vm_name} succeed, vm id: {new_vm_id}."))

            #attach nfs
            instant_hosts = Livemount_info.data_remote_host
            storage_name = Livemount_info.get_nfs_name()
            cluster_id = scp_client.get_cluster_id(az_id)
            add_nfs_result = True
            if not cluster_id:
                raise Exception(f"get az {az_id} cluster id failed, livemount failed.")
            log.info(f"start to mounting nfs storage:{instant_hosts}:{Livemount_info.data_remote_path}.")
            for instant_host in instant_hosts:
                add_nfs_result = scp_client.add_nfs_storage(storage_name, instant_host, Livemount_info.data_remote_path, cluster_id)
                if add_nfs_result is not True:
                    log.warning(f"add nfs storage:{instant_host}:{Livemount_info.data_remote_path} failed, try another.")
                else:
                    log.info(f"add nfs storage:{instant_host}:{Livemount_info.data_remote_path} succeed.")
                    break
            if add_nfs_result is not True:
                raise Exception(f"add nfs storages:{instant_hosts}:{Livemount_info.data_remote_path} failed.")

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
                raise Exception(f"can not get nfs storage id:{instant_host}:{Livemount_info.data_remote_path}, livemount failed.") 

            # change new vm disk base file
            full_cbt_list = Livemount_info.get_full_cbt_files()
            disks_list = list()
            for cbt_file in full_cbt_list:
                disk_id = LivemountApi.get_diskid_from_cbt(cbt_file)
                copy_file = f"{disk_id}.raw"
                data_size_bytes = LivemountApi.get_disk_data_size_from_copy(copy_info, disk_id)
                disk = dict()
                disk["disk_id"] = disk_id
                disk["datastore_id"] = storage_id
                disk["path"] = copy_file
                disks_list.append(disk)
                livemount_size += data_size_bytes
                log.info(f"generate disk info for livemount vm {new_vm_id} disk {disk_id} cur_datasize: {livemount_size}.")
            result = scp_client.rebase_backing_file(new_vm_id, disks_list)
            if result is False:
                raise Exception(f"Failed to rebase vm {new_vm_id} disk {disks_list}.")
            if Livemount_info.is_power_on_vm() is True:
                scp_client.power_on_vm(new_vm_id)
            LivemountApi.update_livemount_progress(SubJobStatusEnum.COMPLETED.value, livemount_size, LivemountErrCode.LIVEMOUNT_SUCCESS, Livemount_info.cache_path)
            livemount_result =  ExecuteResultEnum.SUCCESS
        except Exception as ex:
            log.exception(f"Error details: {ex}")
            if new_vm_id:
                scp_client.delete_vm(new_vm_id)

            if storage_id:
                scp_client.del_nfs_storage(storage_id, cluster_id)

            LivemountApi.update_livemount_progress(SubJobStatusEnum.FAILED.value, 0, LivemountErrCode.LIVEMOUNT_SUCCESS, Livemount_info.cache_path)
            livemount_result = ExecuteResultEnum.INTERNAL_ERROR
        finally:
            return livemount_result

    @exter_attack
    def livemount_post_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'execute restore_post_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        log.info(f"execute restore_post_job success")
        return ExecuteResultEnum.SUCCESS

    @exter_attack
    def livermount_post_job_progress(req_id, job_id, sub_id, std_in):
        progress_info = SubJobDetails(taskId=job_id, subTaskId=sub_id, taskStatus=SubJobStatusEnum.COMPLETED.value,
                                      logDetail=[], progress=Progress.PROGRESS_THIRTY,
                                      dataSize=0, speed=0, extendInfo=None)
        output_result_file(req_id, progress_info.dict(by_alias=True))
        return ExecuteResultEnum.SUCCESS

    def cancle_livemount(req_id, job_id, sub_job_id, std_in):
        try:
            livemount_info = CancelLivemountPara(req_id, job_id, sub_job_id)
            auth_info = livemount_info.get_auth_info()
            if not auth_info:
                raise Exception(f"get login info failed.")

            scp_client = SCPAPIClient(req_id, auth_info)
            LivemountApi.update_livemount_progress(SubJobStatusEnum.RUNNING.value, 0, LivemountErrCode.LIVEMOUNT_SUCCESS, livemount_info.cache_path)
            #shutdown vm
            vm_name = livemount_info.get_livemount_vm_name()
            az_id = livemount_info.get_livemount_az_id()
            if not az_id:
                raise Exception(f"az {az_id} is error, check param.")
            vm_id = scp_client.get_vm_id(vm_name, az_id)
            if vm_id == None:
                log.info(f"vm {vm_name} not found, no need delete vm")
            else:
                if scp_client.get_vm_power_status(vm_id) != "stopped" and scp_client.get_vm_power_status(vm_id) != "stoping":
                    result = scp_client.power_off_vm(vm_id)
                    if result is False:
                        raise Exception(f"power off vm {vm_name} {vm_id} failed.")
                result = scp_client.delete_vm(vm_id)
                if result is False:
                    raise Exception(f"delete vm {vm_name} {vm_id} failed.")
                log.info(f"delete vm {vm_name} {vm_id} success")

            nfs_name = livemount_info.get_nfs_name()
            az_id = livemount_info.get_livemount_az_id()
            if not az_id:
                raise Exception(f"az {az_id} is error, check param.")
            cluster_id = scp_client.get_cluster_id(az_id)
            if not cluster_id:
                raise Exception(f" {az_id} trans to cluster id is error, check param.")

            storage_id = scp_client.get_storage_id(nfs_name)
            if storage_id:
                result = scp_client.del_nfs_storage(storage_id, cluster_id)
                if result is False:
                    raise Exception(f"delete nfs {nfs_name} {storage_id} in cluster {cluster_id} failed.")
            else:
                log.info(f"storage nfs_name not found, no need del storage")
            LivemountApi.update_livemount_progress(SubJobStatusEnum.COMPLETED.value, 0, LivemountErrCode.LIVEMOUNT_SUCCESS, livemount_info.cache_path)
            livemount_result =  ExecuteResultEnum.SUCCESS
        except Exception as ex:
            log.exception(f"Error details: {ex}")
            LivemountApi.update_livemount_progress(SubJobStatusEnum.FAILED.value, 0, LivemountErrCode.LIVEMOUNT_SUCCESS, livemount_info.cache_path)
            livemount_result = ExecuteResultEnum.INTERNAL_ERROR
        finally:
            return livemount_result