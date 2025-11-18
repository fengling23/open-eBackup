from time import sleep
import os
import json

from common.const import ParamConstant
from common.exception.common_exception import ErrCodeException
from common.parse_parafile import get_env_variable
from common.common import read_tmp_json_file

from hci.comm.error_code import ErrorCode
from hci.comm.struct import SCP_AuthType, ScpAuthentication, HCISubType
from hci.logger import log
from hci.comm.parse_param import parse_param_with_jsonschema
from hci.comm.utils import validate_auth_str, validate_ip_str, validate_port_str

class ResourcePara:
    def __init__(self, pid, job_id, sub_id):
        self.pid = pid
        self.job_id = job_id
        self.sub_id = sub_id
        self._auth = ScpAuthentication(auth_type=SCP_AuthType.PASSWD)
        try:
            if os.path.exists("/opt/DataBackup/debug_resource"):
                file_name = "{}{}".format("param", pid)
                file_path = os.path.join(ParamConstant.PARAM_FILE_PATH, file_name)
                json_data = read_tmp_json_file(file_path)
                log.info(f"{file_path} content:")
                log.info(json.dumps(json_data, ensure_ascii=False, indent=2))

            self._body_param = parse_param_with_jsonschema(self.pid)
            self.job_param = self._body_param.get("job", {}).get("jobParam", {})
            if not self._body_param:
                raise Exception(f"Failed to parse job param file is none")
            self._backup_type = None
            self._sub_type = self.job_param.get("subType", HCISubType.SUBTYPE_HCI)
            self._auth.id = pid
            self.set_auth_info()
        except ErrCodeException as e:
            self.clean_auth_info()
            raise ErrCodeException(ErrorCode.OPERATION_FAILED, message="hci ResourceParam init error!") from e

    def get_auth_info(self):
        return self._auth

    def get_resource_type(self):
        return self._body_param.get("condition", {}).get("conditions", {}).get("resourceType", None)

    def get_uuid(self):
        return self._body_param.get("condition", {}).get("conditions", {}).get("uuid", None)

    def get_root_id(self):
        return self._body_param.get("appEnv", {}).get("id", None)

    def get_parent_id(self, index):
        return self._body_param.get("applications", [])[index].get("parentId", None)

    def get_root_name(self):
        return self._body_param.get("appEnv", {}).get("name", None)

    def az_id2name(self, id, az_list):
        for az in az_list:
            if id == az.get("id", None):
                return az.get("name", None)

    def set_auth_info(self):
        """
        从参数中获取hci的云管理平台scp地址
        """
        #self._auth.user_name = get_env_variable(f'appEnv_auth_authKey_{self.pid}')
        #if not validate_auth_str(self._auth.user_name):
        #    log.error(f"Validate user_name Failed! req_id:{self.pid}")
        #    return False
        #self._auth.password = get_env_variable(f'appEnv_auth_authPwd_{self.pid}')
        #if not validate_auth_str(self._auth.password):
        #    log.error(f"Validate password Failed! req_id:{self.pid}")
        #    return False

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

    def get_pages_info(self):
        """
        获取分页信息，用于查询资源
        """
        log.debug(f"Start get_pages_info, req_id:{self.pid}")
        condition = self._body_param.get("condition", {})
        pages_no = condition.get("pageNo", 1) - 1
        page_size = condition.get("pageSize", 200)
        log.debug(f"Page_no:{pages_no}, page_size:{page_size}")
        return pages_no, page_size
