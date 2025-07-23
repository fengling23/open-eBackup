import os

from common.exception.common_exception import ErrCodeException
from common.const import BackupTypeEnum, RepositoryDataTypeEnum, SubJobPolicyEnum, SubJobTypeEnum, SubJobPriorityEnum

from hci.common.error_code import ErrorCode
from hci.common.struct import SCP_AuthType, ScpAuthentication
from hci.logger import log
from hci.common.parse_param import parse_param_with_jsonschema
from hci.common.utils import validate_auth_str, validate_ip_str, validate_port_str

class HCISubType:
    """
    HCI子任务涉及的类型
    """
    SUBTYPE_CLUSTER = "HCICluster"
    SUBTYPE_VM = "HCIVm"
    SUBTYPE_HOST = "HCIHost"

class ResourceSCP:
    def __init__(self, pid, job_id, sub_id):
        self.pid = pid
        self.job_id = job_id
        self.sub_id = sub_id
        self._auth = ScpAuthentication(auth_type=SCP_AuthType.PASSWD)
        try:
            self._body_param = parse_param_with_jsonschema(self.pid)
            self._backup_type = self._body_param.get("job", {}).get("jobParam", {}).get("backupType", BackupTypeEnum.FULL_BACKUP)
            self._auth.id = pid
            self.get_auth_info()
        except ErrCodeException as e:
            self.clean_auth_info()
            raise ErrCodeException(ErrorCode.OPERATION_FAILED, message="hci ResourceParam init error!") from e
        if not self._body_param:
            raise Exception(f"Failed to parse job param file is none")

    def check_backup_job_type(self):
        log.info(f'Start execute check_backup_job_type, pid: {self.pid}, job_id:{self.job_id}')
        if self._backup_type and (self._backup_type == BackupTypeEnum.FULL_BACKUP or self._backup_type == BackupTypeEnum.INCRE_BACKUP):
            return True
        log.error(f"Get wrong backup type! Type:{self._backup_type}")
        return False

    def get_auth_info(self):
        """
        从参数中获取hci的云管理平台scp地址
        """
        log.info("Start get_auth_info!!!")
        self._auth.user_name = self._body_param.get("appEnv").get("extendInfo").get("user")
        if not validate_auth_str(self._auth.user_name):
            log.error(f"Validate user_name Failed! req_id:{self.pid}")
            return False
        self._auth.password = self._body_param.get("appEnv").get("extendInfo").get("password")
        if not validate_auth_str(self._auth.password):
            log.error(f"Validate password Failed! req_id:{self.pid}")
            return False

        self._auth.ak = self._body_param.get("appEnv").get("extendInfo").get("ak")
        if not validate_auth_str(self._auth.ak):
            log.error(f"Validate ak Failed! req_id:{self.pid}")
            return False

        self._auth.sk = self._body_param.get("appEnv").get("extendInfo").get("sk")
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
        log.info("SUCCESS! get_auth_info")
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
        if self._sub_type == HCISubType.SUBTYPE_CLUSTER:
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
