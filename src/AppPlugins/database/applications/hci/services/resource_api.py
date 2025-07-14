from common.exception.common_exception import ErrCodeException
from common.const import ParamConstant
from common.const import ExecuteResultEnum
from hci.common.error_code import ErrorCode
from hci.common.utils import exec_overwrite_file
from hci.services.resource import ResourceSCP
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError
from hci.common.scp_client import SCPAPIClient
from hci.logger import log

class SCPResourceAPI:

    @exter_attack
    def check_application(req_id, job_id, sub_id, std_in):
        """
        功能描述: 检查HCI项目连通性
        """
        log.info("Start action: check_application!!!")
        scp_info = ResourceSCP(req_id)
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
            result_path = os.path.join(ParamConstant.RESULT_PATH, f"result{req_id}")
            body_err_code = ExecuteResultEnum.SUCCESS.value
            err_code = ExecuteResultEnum.SUCCESS.value
            err_msg = "discover resource success!"
            exec_overwrite_file(result_path, {"code": err_code, "bodyErr": body_err_code, "message": err_msg})
            #output_result_file