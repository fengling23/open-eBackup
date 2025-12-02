import threading
from time import sleep
import time
import os
import json
from pathlib import Path

from common.common_models import SubJobModel
from common.exception.common_exception import ErrCodeException
from common.const import ParamConstant, RepositoryDataTypeEnum, SubJobPolicyEnum, SubJobTypeEnum, SubJobPriorityEnum
from common.parse_parafile import get_env_variable
from common.common import read_tmp_json_file

from hci.comm.error_code import ErrorCode
from hci.comm.struct import SCP_AuthType, ScpAuthentication, HCISubType, RestoreJobType, RemoteProtocol
from hci.logger import log
from hci.comm.parse_param import parse_param_with_jsonschema
from hci.comm.utils import validate_auth_str, validate_ip_str, validate_port_str

class RestorePara:
    def __init__(self, pid, job_id, sub_id):
        self.pid = pid
        self.job_id = job_id
        self.sub_id = sub_id
        self._auth = ScpAuthentication(auth_type=SCP_AuthType.PASSWD)
        try:
            if os.path.exists("/opt/DataBackup/debug_restore"):
                file_name = "{}{}".format("param", pid)
                file_path = os.path.join(ParamConstant.PARAM_FILE_PATH, file_name)
                json_data = read_tmp_json_file(file_path)
                log.info(f"{file_path} content:")
                log.info(json.dumps(json_data, ensure_ascii=False, indent=2))

            self._body_param = parse_param_with_jsonschema(self.pid)
            self.job_body = self._body_param.get("job", {})
            self.job_param = self.job_body.get("jobParam", {})
            if not self.job_param:
                raise Exception(f"Failed to parse job param file is none")

            self.cache_path = self.get_copy_mount_path(RepositoryDataTypeEnum.CACHE_REPOSITORY.value)
            self.data_path = self.get_copy_mount_path(RepositoryDataTypeEnum.DATA_REPOSITORY.value)
            self.meta_path = self.get_copy_mount_path(RepositoryDataTypeEnum.META_REPOSITORY.value)
            self.data_remote_path = self.get_copy_remote_path(RepositoryDataTypeEnum.DATA_REPOSITORY.value)
            self.data_remote_host = self.get_copy_remote_host(RepositoryDataTypeEnum.DATA_REPOSITORY.value)
            self.data_remote_name = self.get_copy_remote_name(RepositoryDataTypeEnum.DATA_REPOSITORY.value)
            self._sub_type = self.job_body.get("targetObject", {}).get("subType", HCISubType.SUBTYPE_VM)
            self._auth.id = pid
            self.set_auth_info()
        except ErrCodeException as e:
            self.clean_auth_info()
            raise ErrCodeException(ErrorCode.OPERATION_FAILED, message="hci ResourceParam init error!") from e

    def get_auth_info(self):
        return self._auth

    def get_copy_info_files(self):
        path = Path(self.meta_path)
        if not path.exists() or not path.is_dir():
            return []
        copy_info_files = [ str(file.absolute()) for file in path.glob("copy_info_*") if file.is_file()]
        return copy_info_files[0]

    def get_restore_volume_infos(self):
        restore_volume_list = self.job_body.get("restoreSubObjects", [])
        restore_volume_infos = list()
        for restore_volume in restore_volume_list:
            restore_volume_result = {}
            target_volume = json.loads(restore_volume.get("extendInfo", {}).get("targetVolume", {}))
            source_volume = json.loads(restore_volume.get("extendInfo", {}).get("sourceVolume", {}))
            log.info(f"target: {target_volume}, source: {source_volume}")
            restore_volume_result["targetDisk"] = target_volume["name"]
            restore_volume_result["sourceDisk"] = source_volume["name"]
            restore_volume_result["targetDiskSize"] = source_volume["size_mb"]
            restore_volume_result["sourceDiskSize"] = source_volume["size_mb"]
            restore_volume_infos.append(restore_volume_result)
        return restore_volume_infos

    def get_full_cbt_files(self):
        path = Path(self.meta_path)
        if not path.exists() or not path.is_dir():
            return []
        full_cbt = [ str(file.absolute()) for file in path.glob("restore_*") if file.is_file()]
        return full_cbt

    def get_full_cbt_file(self, vm_id, disk_id):
        path = Path(self.meta_path)
        if not path.exists() or not path.is_dir():
            return []
        file_pattern = f"restore_{vm_id}_{disk_id}.csv"

        for file in path.glob(file_pattern):
            if file.is_file():
                return str(file.absolute())
        return None

    def get_copy_file(self, disk_id):
        copy_file_name = f"{disk_id}.raw"
        path = Path(self.data_path)/copy_file_name
        if path.exists() and path.is_file():
            return str(path.absolute())
        else:
            return None

    def get_net_adapts_config(self):
        result_list = []
        interfaces = self.job_body.get("extendInfo", {}).get("bridgeInterface", None)
        interfaces_detail = json.loads(interfaces)
        for interface in interfaces_detail["detail"]:
            result = dict()
            result["vif_id"] = interface["portGroup"]["vif_id"]
            if "portId" in interface["portGroup"] and "bvswitchId" in interface["portGroup"]:
                result["port_id"] = interface["portGroup"]["portId"]
                result["device_id"] = interface["portGroup"]["bvswitchId"]
            else:
                result["device_id"] = interface["portGroup"]["dvswitchId"]
            result["connected"] = 1 if self.is_active_netadapter() else 0
            result_list.append(result)
        return result_list

    def is_active_netadapter(self):
        if self.job_body.get("extendInfo", {}).get("openInterface", "false") == "true":
            return True
        return False

    def is_power_on_vm(self):
        if self.job_body.get("extendInfo", {}).get("powerState", "0") == "1":
            return True
        return False

    def get_target_az_id(self):
        storage_detail = self.job_body.get("extendInfo", {}).get("storageDetail", None)
        if storage_detail is None:
            return None
        storage_detail_dict = json.loads(storage_detail)
        return storage_detail_dict.get("azId", None)

    def get_target_host_id(self):
        storage_detail = self.job_body.get("extendInfo", {}).get("storageDetail", None)
        if storage_detail is None:
            return None
        storage_detail_dict = json.loads(storage_detail)
        return storage_detail_dict.get("hostId", None)

    def get_target_datastore_id(self):
        storage_detail = self.job_body.get("extendInfo", {}).get("storageDetail", None)
        if storage_detail is None:
            return None
        storage_detail_dict = json.loads(storage_detail)
        return storage_detail_dict.get("storageId", None)

    def get_target_storagetag_id(self):
        storage_detail = self.job_body.get("extendInfo", {}).get("storageDetail", None)
        if storage_detail is None:
            return None
        storage_detail_dict = json.loads(storage_detail)
        return storage_detail_dict.get("storageTagId", None)

    def get_restore_type(self):
        restore_type = self.job_param.get("restoreType", RestoreJobType.NORMAL_RESTORE)
        return restore_type

    def get_new_vm_name(self):
        return self.job_body.get("extendInfo", {}).get("vmName", None)

    def get_copy_vm_id(self):
        return self.job_body.get("copies", {})[0].get("protectObject", {}).get("id", None)

    def get_target_vm_id(self):
        return self.job_body.get("targetObject", {}).get("id", None)

    def is_recover_original_location(self):
        if self.job_body.get("extendInfo", {}).get("targetLocation", "original") == "original":
            return True
        return False
 
    def get_copy_mount_path(self, repo_type):
        repositories_json = self.job_body.get("copies", {})[0].get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                path = repository.get("path", [""])[0]
                return path
        return ""

    def get_copy_remote_path(self, repo_type):
        repositories_json = self.job_body.get("copies", {})[0].get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                path = repository.get("remotePath", "")
                return path
        return ""

    def get_copy_remote_name(self, repo_type):
        repositories_json = self.job_body.get("copies", {})[0].get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                name = repository.get("remoteName", "")
                return name
        return ""

    def get_copy_remote_host(self, repo_type):
        remote_host_list = []
        repositories_json = self.job_body.get("copies", {})[0].get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                remote_hosts = repository.get("remoteHost", [])
                for remote_host in remote_hosts:
                    if remote_host.get("supportProtocol", "") == RemoteProtocol.PROTOCAL_NFS_CIFS:
                        remote_ip = remote_host.get("ip", "")
                        remote_host_list.append(remote_ip)
                return remote_host_list
        return ""

    def get_repo_info(self, repo_type):
        repositories_json = self.job_body.get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                return repository
        return ""

    def set_auth_info(self):
        """
        从参数中获取hci的云管理平台scp地址
        """
        #self._auth.user_name = get_env_variable(f'job_targetEnv_auth_authKey_{self.pid}')
        #if not validate_auth_str(self._auth.user_name):
        #    log.error(f"Validate user_name Failed! req_id:{self.pid}")
        #    return False
        #self._auth.password = get_env_variable(f'job_targetEnv_auth_authPwd_{self.pid}')
        #if not validate_auth_str(self._auth.password):
        #    log.error(f"Validate password Failed! req_id:{self.pid}")
        #    return False

        self._auth.ak = self.job_body.get("targetEnv", {}).get("auth", {}).get("extendInfo", {}).get("ak", None)
        if not validate_auth_str(self._auth.ak):
            log.error(f"Validate ak Failed! req_id:{self.pid}")
            return False

        self._auth.sk = get_env_variable(f'job_targetEnv_auth_extendInfo_sk_{self.pid}')
        if not validate_auth_str(self._auth.sk):
            log.error(f"Validate sk Failed! req_id:{self.pid}")
            return False

        self._auth.endpoint = self.job_body.get("targetEnv").get("endpoint", None)
        if not validate_ip_str(self._auth.endpoint):
            log.error(f"Validate ip Failed! req_id:{self.pid}")
            return False
        self._auth.port = self.job_body.get("targetEnv").get("port")
        if not validate_port_str(self._auth.port):
            log.error(f"Validate port Failed! req_id:{self.pid}")
            return False
        log.info("set login info succeed")
        return True

    def clean_auth_info(self):
        """
        清理认证信息
        """
        self._auth.user_name = None
        self._auth.password = None
        self._auth.ak = None
        self._auth.sk = None
        log.info(" clean login info succeed.")

    def get_sub_job(self):
        log.info("start to gen_sub_job!")
        if self._sub_type == HCISubType.SUBTYPE_HOSTPOOL:
            log.debug(f"Generate subjob model:jobid{self.job_id},subjob:{self.sub_id}")
            sub_job = SubJobModel(jobId=self.job_id, jobType=SubJobTypeEnum.BUSINESS_SUB_JOB.value,
                                  jobName="sub_cluster", policy=SubJobPolicyEnum.LOCAL_NODE.value,
                                  jobPriority=SubJobPriorityEnum.JOB_PRIORITY_1.value).dict(by_alias=True)
            return sub_job
        elif self._sub_type == HCISubType.SUBTYPE_VM:
            sub_job = SubJobModel(jobId=self.job_id, jobType=SubJobTypeEnum.BUSINESS_SUB_JOB.value,
                                  jobName="sub_vm", policy=SubJobPolicyEnum.LOCAL_NODE.value,
                                  jobPriority=SubJobPriorityEnum.JOB_PRIORITY_1.value).dict(by_alias=True)
            return sub_job
        elif self._sub_type == HCISubType.SUBTYPE_HOST:
            sub_job = SubJobModel(jobId=self.job_id, jobType=SubJobTypeEnum.BUSINESS_SUB_JOB.value,
                                  jobName="sub_host", policy=SubJobPolicyEnum.LOCAL_NODE.value,
                                  jobPriority=SubJobPriorityEnum.JOB_PRIORITY_1.value).dict(by_alias=True)
            return sub_job
        raise ErrCodeException(err_code=ErrorCode.PARAM_FAILED, message=str(ErrorCode.PARAM_FAILED.value))
