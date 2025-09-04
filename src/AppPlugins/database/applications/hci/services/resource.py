import threading
from time import sleep
import time
import os
import json

from common.common_models import SubJobModel
from common.const import ParamConstant
from common.exception.common_exception import ErrCodeException
from common.const import BackupTypeEnum, RepositoryDataTypeEnum, SubJobPolicyEnum, SubJobTypeEnum, SubJobPriorityEnum, SysData
from common.parse_parafile import get_env_variable
from common.common import read_tmp_json_file

from hci.comm.error_code import ErrorCode
from hci.comm.struct import SCP_AuthType, ScpAuthentication
from hci.logger import log
from hci.comm.parse_param import parse_param_with_jsonschema
from hci.comm.utils import validate_auth_str, validate_ip_str, validate_port_str

class HCISubType:
    """
    HCI子任务涉及的类型
    """
    SUBTYPE_CLUSTER = "HCICluster"
    SUBTYPE_VM = "HCIVm"
    SUBTYPE_HOST = "HCIHost"
    SUBTYPE_HCI = "HCI"
    SUBTYPE_HOSTPOOL = "HCIHostPool"

class ResourceSCP:
    def __init__(self, pid, job_id, sub_id):
        self.pid = pid
        self.job_id = job_id
        self.sub_id = sub_id
        self._auth = ScpAuthentication(auth_type=SCP_AuthType.PASSWD)
        try:
            file_name = "{}{}".format("param", pid)
            file_path = os.path.join(ParamConstant.PARAM_FILE_PATH, file_name)
            json_data = read_tmp_json_file(file_path)
            log.info(f"{file_path} content:")
            log.info(json.dumps(json_data, ensure_ascii=False, indent=2))

            self._body_param = parse_param_with_jsonschema(self.pid)
            self.job_param = self._body_param.get("job", {}).get("jobParam", {})
            if not self._body_param:
                raise Exception(f"Failed to parse job param file is none")
            self.cache_path = self.get_mount_path(RepositoryDataTypeEnum.CACHE_REPOSITORY.value)
            self.log_path = self.get_mount_path(RepositoryDataTypeEnum.LOG_REPOSITORY.value)
            self.data_path = self.get_mount_path(RepositoryDataTypeEnum.DATA_REPOSITORY.value)
            self.meta_path = self.get_mount_path(RepositoryDataTypeEnum.META_REPOSITORY.value)
            self._backup_type = None
            self._sub_type = self.job_param.get("subType", HCISubType.SUBTYPE_CLUSTER)
            self._auth.id = pid
            self.get_auth_info()
        except ErrCodeException as e:
            self.clean_auth_info()
            raise ErrCodeException(ErrorCode.OPERATION_FAILED, message="hci ResourceParam init error!") from e

    def get_resource_type(self):
        return self._body_param.get("condition", {}).get("conditions", {}).get("resourceType", None)

    def get_root_id(self):
        return self._body_param.get("appEnv", {}).get("id", None)

    def get_root_name(self):
        return self._body_param.get("appEnv", {}).get("name", None)

    def az_id2name(self, id, az_list):
        for az in az_list:
            if id == az.get("id", None):
                return az.get("name", None)

    def get_condition_start(self):
        return self._body_param.get("condition", {}).get("pageNo", 1)

    def get_condition_pagesize(self):
        return self._body_param.get("condition", {}).get("pageSize", 200)

    def get_mount_path(self, repo_type):
        repositories_json = self.job_param.get("repositories", [])
        for repository in repositories_json:
            repository_type = repository.get("repositoryType", "")
            if str(repository_type) == str(repo_type):
                path = repository.get("path", [""])[0]
                return path
        return ""

    def check_backup_job_type(self):
        log.info(f'Start execute check_backup_job_type, pid: {self.pid}, job_id:{self.job_id}')
        self._backup_type = self.job_param.get("backupType", BackupTypeEnum.FULL_BACKUP)
        if self._backup_type and (self._backup_type == BackupTypeEnum.FULL_BACKUP or self._backup_type == BackupTypeEnum.INCRE_BACKUP):
            return True
        log.error(f"Get wrong backup type! Type:{self._backup_type}")
        return False

    def get_backup_objects(self):
        return self._body_param.get("job", {}).get("jobParam", {}).get("backupObject", [])

    def get_vm_checkpoint(self, vm_id):
        return self._body_param.get("job", {}).get("jobParam", {}).get("backupObject", {}).get("vm_checkpoint", {}).get(vm_id, "")

    def get_backup_type(self):
        return self._body_param.get("job", {}).get("jobParam", {}).get("backupType", BackupTypeEnum.FULL_BACKUP)

    def get_auth_info(self):
        """
        从参数中获取hci的云管理平台scp地址
        """
        log.info("Start get_auth_info!!!")
        self._auth.user_name = get_env_variable(f'appEnv_auth_authKey_{self.pid}')
        if not validate_auth_str(self._auth.user_name):
            log.error(f"Validate user_name Failed! req_id:{self.pid}")
            return False
        self._auth.password = get_env_variable(f'appEnv_auth_authPwd_{self.pid}')
        if not validate_auth_str(self._auth.password):
            log.error(f"Validate password Failed! req_id:{self.pid}")
            return False

        self._auth.ak = self._body_param.get("appEnv", {}).get("auth", {}).get("extendInfo", {}).get("ak", None)
        if not validate_auth_str(self._auth.ak):
            log.error(f"Validate ak Failed! req_id:{self.pid}")
            return False

        self._auth.sk = get_env_variable(f'appEnv_auth_extendInfo_sk_{self.pid}')
        if not validate_auth_str(self._auth.sk):
            log.error(f"Validate sk Failed! req_id:{self.pid}")
            return False

        self._auth.endpoint = self._body_param.get("appEnv").get("endpoint")
        if not validate_ip_str(self._auth.endpoint):
            log.error(f"Validate ip Failed! req_id:{self.pid}")
            return False
        self._auth.port = self._body_param.get("appEnv").get("port")
        if not validate_port_str(self._auth.port):
            log.error(f"Validate port Failed! req_id:{self.pid}")
            return False
        log.info("get_auth_info succeed")
        return True

    def clean_auth_info(self):
        """
        清理认证信息
        """
        log.info("Start clean_auth_info!!!")
        self._auth.user_name = None
        self._auth.password = None
        self._auth.ak = None
        self._auth.sk = None
        log.info("SUCCESS! clean_auth_info")

    def get_pages_info(self):
        """
        获取分页信息，用于查询资源
        """
        log.debug(f"Start get_pages_info, req_id:{self.pid}")
        condition = self._body_param.get("condition")
        pages_no = condition.get("pageNo")
        page_size = condition.get("pageSize")
        page_start = pages_no * page_size
        log.debug(f"Page_no:{pages_no}, page_size:{page_size}, page_start:{page_start}")
        return page_start, page_size, pages_no

    def get_sub_job(self):
        log.info("Step 5-1 start to gen_sub_job!")
        if self._sub_type == HCISubType.SUBTYPE_HOSTPOOL:
            log.debug(f"Generate subjob model:jobid{self.job_id},subjob:{self.sub_id}")
            sub_job = SubJobModel(jobId=self.job_id, jobType=SubJobTypeEnum.BUSINESS_SUB_JOB.value,
                                  jobName="sub_cluster", policy=SubJobPolicyEnum.ANY_NODE.value,
                                  jobPriority=SubJobPriorityEnum.JOB_PRIORITY_1.value).dict(by_alias=True)
            log.debug(f"Sub job:{sub_job}")
            return sub_job
        elif self._sub_type == HCISubType.SUBTYPE_VM:
            sub_job = SubJobModel(jobId=self.job_id, jobType=SubJobTypeEnum.BUSINESS_SUB_JOB.value,
                                  jobName="sub_vm", policy=SubJobPolicyEnum.ANY_NODE.value,
                                  jobPriority=SubJobPriorityEnum.JOB_PRIORITY_1.value).dict(by_alias=True)
            return sub_job
        elif self._sub_type == HCISubType.SUBTYPE_HOST:
            sub_job = SubJobModel(jobId=self.job_id, jobType=SubJobTypeEnum.BUSINESS_SUB_JOB.value,
                                  jobName="sub_host", policy=SubJobPolicyEnum.ANY_NODE.value,
                                  jobPriority=SubJobPriorityEnum.JOB_PRIORITY_1.value).dict(by_alias=True)
            return sub_job
        raise ErrCodeException(err_code=ErrorCode.PARAM_FAILED, message=str(ErrorCode.PARAM_FAILED.value))

class BackupResourceContext(object):
    """
    backup Resource,
    """
    def __init__(self, client, server_id: str, resource_type: str = 'BACKUP') -> None:
        from hci.comm.scp_client import SCPAPIClient
        if not isinstance(client, SCPAPIClient):
            raise TypeError("client must be an instance of SCPAPIClient")

        self._client = client
        self._server_id = server_id
        self._resource_type = resource_type
        self._backupresource_id = None
        self._monitor = None
        self._monitor_running = False
        self._ca_cert = None

    def create_monitor(self):
        # create monitor thread to update backup resource
        def update_backup_resource():
            while self._monitor_running:
                try:
                    status, ca_cert, remain_time = self._client.query_backup_resource(self._backupresource_id)
                    if remain_time is None:
                        log.error("remain_time attribute does not exist")
                        continue  # 继续监控而不是崩溃
                    if remain_time < 60:
                        self._client.update_backup_resource(self._backupresource_id)
                except Exception as e:
                    log.error(f"query or update {self._backupresource_id} error in monitor thread: {e}")
                sleep(10)
        self._monitor_running = True
        self._monitor = threading.Thread(target=update_backup_resource)
        self._monitor.start()

    def __enter__(self):
        try:
            self._backupresource_id, self._ca_cert = self._client.create_backup_resource(
                self._server_id, self._resource_type)
            self.create_monitor()
            log.info(f"Created backup resource {self._backupresource_id}")
            return self._ca_cert
        except Exception as e:
            log.error(f"Failed to create backup resource: {e}")
            # 发生异常时尝试清理
            self.__exit__(type(e), e, None)
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        # delete backup resource
        if self._monitor:
            log.info("stop backup resource monitor when context exit")
            self._monitor_running = False
            self._monitor.join(timeout=10.0)
            if self._monitor.is_alive():
                log.warning(f"{self._backupresource_id}-{self._server_id} Monitor thread did not terminate within timeout")
        if self._backupresource_id:
            try:
                self._client.delete_backup_resource(self._backupresource_id)
                log.info(f"delete backup resource {self._backupresource_id}")
            except Exception as e:
                log.error(f"Failed to delete backup resource: {e}")
        return False  # Do not suppress exceptions    

class SnapshotContext(object):
    """
    snapshot resource context
    """

    def __init__(self, client, server_id: str) -> None:
        from hci.comm.scp_client import SCPAPIClient
        if not isinstance(client, SCPAPIClient):
            raise TypeError("client must be an instance of SCPAPIClient")
        self._client = client
        self._server_id = server_id
        self._snap_id = None

    def __enter__(self):
        snap_name = time.strftime("%Y-%m-%d %H-%M-%S", time.localtime())
        self._snap_id = self._client.create_snapshot_for_vm(
            self._server_id,
            f"Revault-backup-{snap_name}",
            f"Revault-backup")
        log.info(f"create snapshot {self._snap_id}")
        return self._snap_id

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._snap_id:
            self._client.delete_snapshot(self._server_id, self._snap_id)
            log.info(f"delete snapshot {self._snap_id}")

