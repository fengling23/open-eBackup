import os

from common.exception.common_exception import ErrCodeException
from common.const import ParamConstant
from common.const import ExecuteResultEnum
from common.common import exter_attack
from common.util.exec_utils import exec_overwrite_file
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError
from hci.common.scp_client import SCPAPIClient
from hci.common.error_code import ErrorCode
from hci.services.resource import ResourceSCP
from hci.logger import log

class SCPResourceAPI:

    @exter_attack
    def check_application(req_id, job_id, sub_id, std_in):
        """
        功能描述: 检查HCI项目连通性
        """
        log.info("Start action: check_application!!!")
        scp_info = ResourceSCP(req_id, job_id, sub_id)
        scp_client = SCPAPIClient(req_id, scp_info) 
        result_path = os.path.join(ParamConstant.RESULT_PATH, f"result{req_id}")

        try:
            body_err_code = ExecuteResultEnum.SUCCESS.value
            err_code = ExecuteResultEnum.SUCCESS.value
            err_msg = "Check connection success!"
            if not scp_client.get_public_key():
                err_code = ExecuteResultEnum.ERROR.value
                body_err_code = ExecuteResultEnum.ERROR.value
                err_msg = "Check connection failed!"
                return
            log.info(f"Action check_application completed req:{req_id}.")
        except ErrCodeException as err:
            body_err_code = err.error_code
            err_code = err.error_code
            err_msg = err.error_message
            log.error(f"Action check_application ErrCodeException failed.{err}")
        except HTTPError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action check_application HTTPError failed."
            log.error(f"Action check_application HTTPError failed.{err}")
        except MaxRetryError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action check_application MaxRetryError failed."
            log.error(f"Action check_application MaxRetryError failed.{err}")
        except Exception as e:
            body_err_code = ErrorCode.UNKNOWN_ERROR
            err_code = ErrorCode.UNKNOWN_ERROR
            err_msg = f"Action check_application unknown error:{e}"
            log.error(f"Action check_application unknown error:{e}")
        finally:
            exec_overwrite_file(result_path, {"code": err_code, "bodyErr": body_err_code, "message": err_msg})
            scp_info.clean_auth_info()

    @exter_attack
    def list_application_resource(req_id, job_id, sub_id, std_in):
        log.info("Start action: list_application_resource!!!")
        scp_info = ResourceSCP(req_id, job_id, sub_id)
        scp_client = SCPAPIClient(req_id, scp_info) 
        try:
            all_servers, total = scp_client.list_all_servers()
            result_path = os.path.join(ParamConstant.RESULT_PATH, f"result{req_id}")
            body_err_code = ExecuteResultEnum.SUCCESS.value
            err_code = ExecuteResultEnum.SUCCESS.value
            err_msg = "list resource success!"
            response_data = {}
            if not all_servers or total == 0:
                log.error(f"Failed to list all servers for req_id: {req_id}")
                err_code = ExecuteResultEnum.ERROR.value
                body_err_code = ExecuteResultEnum.ERROR.value
                err_msg = "list server failed!"
                response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
                return

            all_hosts, total = scp_client.list_all_hosts()
            if not all_hosts or total == 0:
                log.error(f"Failed to list all hosts for req_id: {req_id}")
                err_code = ExecuteResultEnum.ERROR.value
                body_err_code = ExecuteResultEnum.ERROR.value
                err_msg = "list host failed!"
                response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
                return

            all_clusters, total = scp_client.list_all_clusters()
            if not all_clusters or total == 0:
                log.error(f"Failed to list all clusters for req_id: {req_id}")
                err_code = ExecuteResultEnum.ERROR.value
                body_err_code = ExecuteResultEnum.ERROR.value
                err_msg = "list cluster failed!"
                response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
                return

            all_storages, total = scp_client.list_all_storages()
            if not all_storages or total == 0:
                log.error(f"Failed to list all storages for req_id: {req_id}")
                err_code = ExecuteResultEnum.ERROR.value
                body_err_code = ExecuteResultEnum.ERROR.value
                err_msg = "list storage failed!"
                response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
                return

            response_data = {
                "code": err_code,
                "bodyErr": body_err_code,
                "message": err_msg,
                "data": {
                    "hosts": all_hosts,#[page_start:limit],
                    "servers": all_servers,#[page_start:limit],
                    "clusters": all_clusters,#[page_start:limit]
                    "storages": all_storages,#[page_start:limit]
                }
            }
            log.info(f"Action list_application_resource completed req:{req_id}.")
        except ErrCodeException as err:
            body_err_code = err.error_code
            err_code = err.error_code
            err_msg = err.error_message
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.error(f"Action check_application ErrCodeException failed.{err}")
        except HTTPError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action check_application HTTPError failed."
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.error(f"Action check_application HTTPError failed.{err}")
        except MaxRetryError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action check_application MaxRetryError failed."
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.error(f"Action check_application MaxRetryError failed.{err}")
        except Exception as e:
            body_err_code = ErrorCode.UNKNOWN_ERROR
            err_code = ErrorCode.UNKNOWN_ERROR
            err_msg = f"Action check_application unknown error:{e}"
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.error(f"Action check_application unknown error:{e}")
        finally:
            exec_overwrite_file(result_path, response_data)
            scp_info.clean_auth_info()