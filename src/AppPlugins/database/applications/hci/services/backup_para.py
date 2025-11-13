import threading
from time import sleep
import time
import os
import json

from datetime import datetime, timezone
from common.common_models import SubJobModel, Copy, CopyInfoRepModel, ReportCopyInfoModel
from common.exception.common_exception import ErrCodeException
from common.const import ParamConstant, BackupTypeEnum, RepositoryDataTypeEnum, SubJobPolicyEnum, SubJobTypeEnum, SubJobPriorityEnum, RepoProtocalType
from common.parse_parafile import get_env_variable
from common.common import read_tmp_json_file

from hci.comm.error_code import ErrorCode
from hci.comm.struct import SCP_AuthType, ScpAuthentication, HCISubType
from hci.logger import log
from hci.comm.parse_param import parse_param_with_jsonschema
from hci.comm.utils import validate_auth_str, validate_ip_str, validate_port_str

class BackupPara:
    def __init__(self, pid, job_id, sub_id):
        self.pid = pid
        self.job_id = job_id
        self.sub_id = sub_id
        self._auth = ScpAuthentication(auth_type=SCP_AuthType.PASSWD)
        try:
            if os.path.exists("/opt/DataBackup/debug_backup"):
                file_name = "{}{}".format("param", pid)
                file_path = os.path.join(ParamConstant.PARAM_FILE_PATH, file_name)
                json_data = read_tmp_json_file(file_path)
                log.info(f"{file_path} content:")
                log.info(json.dumps(json_data, ensure_ascii=False, indent=2))

            self._body_param = parse_param_with_jsonschema(self.pid)
            self.job_body = self._body_param.get("job", {})
            self.job_param = self.job_body.get("jobParam", {})
            self.cap_threshold = int(self.job_body.get("extendInfo", {}).get("available_capacity_threshold", "20"))
            if not self.job_param:
                raise Exception(f"Failed to parse job param file is none")

            self.copy_id = self.job_body.get("copy", [])[0].get("id", "")
            self.cache_path = self.get_mount_path(RepositoryDataTypeEnum.CACHE_REPOSITORY.value)
            self.data_path = self.get_mount_path(RepositoryDataTypeEnum.DATA_REPOSITORY.value)
            self.meta_path = self.get_mount_path(RepositoryDataTypeEnum.META_REPOSITORY.value)
            self._backup_type = self.job_param.get("backupType", BackupTypeEnum.FULL_BACKUP)
            self._sub_type = self._body_param.get("job", {}).get("protectObject", {}).get("subType", HCISubType.SUBTYPE_HCI)
            self._auth.id = pid
            self.set_auth_info()
        except ErrCodeException as e:
            self.clean_auth_info()
            raise ErrCodeException(ErrorCode.OPERATION_FAILED, message="hci ResourceParam init error!") from e

    def get_auth_info(self):
        return self._auth

    def is_all_disk(self):
        return self.job_body.get("extendInfo", {}).get("all_disk", None)

    def is_full_backup(self):
        return self._backup_type == BackupTypeEnum.FULL_BACKUP
    
    def change_full_backup(self):
        self._backup_type = BackupTypeEnum.FULL_BACKUP

    def is_incr_backup(self):
        return self._backup_type == BackupTypeEnum.INCRE_BACKUP

    def get_disk_list(self):
        disk_info_str = self.job_body.get("extendInfo", {}).get("disk_info", "[]")
        try:
            disk_list = json.loads(disk_info_str)
            if not isinstance(disk_list, list):
                disk_list = []
        except json.JSONDecodeError:
            disk_list = []
        disk_result = []
        for disk_obj in disk_list:
            if not isinstance(disk_obj, dict):
                continue
            disk_id = disk_obj.get("uuid")
            if disk_id:
                disk_result.append(disk_id)
        return disk_result

    def get_root_id(self):
        return self._body_param.get("protectEnv", {}).get("id", None)

    def get_root_name(self):
        return self._body_param.get("protectEnv", {}).get("name", None)

    def az_id2name(self, id, az_list):
        for az in az_list:
            if id == az.get("id", None):
                return az.get("name", None)

    def get_mount_path(self, repo_type):
        repositories_json = self.job_body.get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                path = repository.get("path", [""])[0]
                return path
        return ""

    def get_repo_info(self, repo_type):
        repositories_json = self.job_body.get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                return repository
        return ""

    def check_backup_job_type(self):
        log.info(f'execute check_backup_job_type, pid: {self.pid}, job_id:{self.job_id}')
        self._backup_type = self.job_param.get("backupType", BackupTypeEnum.FULL_BACKUP)
        if self._backup_type and (self._backup_type == BackupTypeEnum.FULL_BACKUP or self._backup_type == BackupTypeEnum.INCRE_BACKUP):
            return True
        log.error(f"Get wrong backup type! Type:{self._backup_type}")
        return False

    def get_backup_vmid(self):
        return self.job_body.get("protectObject", {}).get("id", None)

    def get_backup_type(self):
        return self.job_param.get("backupType", BackupTypeEnum.FULL_BACKUP)

    def set_auth_info(self):
        """
        从参数中获取hci的云管理平台scp地址
        """
        #self._auth.user_name = get_env_variable(f'job_protectEnv_auth_authKey_{self.pid}')
        #if not validate_auth_str(self._auth.user_name):
        #    log.error(f"Validate user_name Failed! req_id:{self.pid}")
        #    return False
        #self._auth.password = get_env_variable(f'job_protectEnv_auth_authPwd_{self.pid}')
        #if not validate_auth_str(self._auth.password):
        #    log.error(f"Validate password Failed! req_id:{self.pid}")
        #    return False

        self._auth.ak = self.job_body.get("protectEnv", {}).get("auth", {}).get("extendInfo", {}).get("ak", None)
        if not validate_auth_str(self._auth.ak):
            log.error(f"Validate ak Failed! req_id:{self.pid}")
            return False

        self._auth.sk = get_env_variable(f'job_protectEnv_auth_extendInfo_sk_{self.pid}')
        if not validate_auth_str(self._auth.sk):
            log.error(f"Validate sk Failed! req_id:{self.pid}")
            return False

        self._auth.endpoint = self.job_body.get("protectEnv").get("endpoint", None)
        if not validate_ip_str(self._auth.endpoint):
            log.error(f"validate ip Failed! req_id:{self.pid}")
            return False
        self._auth.port = self.job_body.get("protectEnv").get("port")
        if not validate_port_str(self._auth.port):
            log.error(f"validate port Failed! req_id:{self.pid}")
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
        log.info("clean login info completed")

    def get_sub_job(self):
        log.info("step 5-1 start to gen_sub_job!")
        if self._sub_type == HCISubType.SUBTYPE_HOSTPOOL:
            log.debug(f"generate subjob model:jobid{self.job_id},subjob:{self.sub_id}")
            sub_job = SubJobModel(jobId=self.job_id, jobType=SubJobTypeEnum.BUSINESS_SUB_JOB.value,
                                  jobName="sub_cluster", policy=SubJobPolicyEnum.LOCAL_NODE.value,
                                  jobPriority=SubJobPriorityEnum.JOB_PRIORITY_1.value).dict(by_alias=True)
            log.debug(f"sub job:{sub_job}")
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
    
    def build_date_time(self, back_time):
        dt = datetime.fromisoformat(back_time)
        dt_utc = dt.astimezone(timezone.utc)
        timestamp_seconds = dt_utc.timestamp()
        return timestamp_seconds

    def build_copy_repositories(self, vmconf_dict, change_id):
        """构建副本持久仓信息"""
        repo_type = RepositoryDataTypeEnum.DATA_REPOSITORY.value
        copy_repo_info = self.get_repo_info(repo_type)
        remote_path = copy_repo_info.get("remotePath")
        repo_models = CopyInfoRepModel(
                id=self.copy_id, repositoryType=copy_repo_info.get("repositoryType"),
                isLocal=copy_repo_info.get("isLocal"), protocol="NFS",
                remotePath=remote_path, remoteHost=copy_repo_info.get("remoteHost"),
                extendInfo={
                    "vm_conf": vmconf_dict,
                    "checkpoint_id": change_id
                }).dict(by_alias=True)
        return repo_models

    def build_copy_info(self, bak_info:dict):
        vmconf_dict = bak_info.get("vm_conf", {})  
        change_id = bak_info.get("checkpoint_id", 0)
        data_rep_rsp = self.build_copy_repositories(vmconf_dict, change_id)
        copy_info = Copy(id=str(self.copy_id),
                         format=self._backup_type,
                         extendInfo=data_rep_rsp)
        report_copy_info = ReportCopyInfoModel(jobId=str(self.job_id),
                                               copy=copy_info.dict(by_alias=True))
        return report_copy_info.dict(by_alias=True)