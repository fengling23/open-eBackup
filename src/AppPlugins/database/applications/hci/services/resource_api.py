import os
import json

from common.exception.common_exception import ErrCodeException
from common.const import ParamConstant
from common.const import ExecuteResultEnum
from common.common import exter_attack, output_result_file, read_tmp_json_file
from common.common_models import ActionResult
from common.util.exec_utils import exec_overwrite_file
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError
from hci.comm.scp_client import SCPAPIClient
from hci.comm.error_code import ErrorCode
from hci.services.resource_para import ResourcePara
from hci.comm.struct import HCISubType
from hci.services.response import ListResRespApi
from hci.logger import log

class SCPResourceAPI:

    @exter_attack
    def check_application(req_id, job_id, sub_id, std_in):
        """
        功能描述: 检查HCI项目连通性
        """
        log.info("Start action: check_application!!!")
        scp_info = ResourcePara(req_id, job_id, sub_id)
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
            body_err_code = ErrorCode.OPERATION_FAILED
            err_code = ErrorCode.OPERATION_FAILED
            err_msg = f"Action check_application unknown error:{e}"
            log.error(f"Action check_application unknown error:{e}")
        finally:
            exec_overwrite_file(result_path, {"code": err_code, "bodyErr": body_err_code, "message": err_msg})
            scp_info.clean_auth_info()

    @exter_attack
    def query_cluster(req_id, job_id, sub_id, std_in):
        log.info("Start action: query!!!")
        scp_info = ResourcePara(req_id, job_id, sub_id)
        auth_info = scp_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        try:
            cluster_response = scp_client.do_query_cluster()
            if cluster_response is None:
                result = ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                      body_err=ErrorCode.AUTH_FAILED,
                                      message=ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT.value).dict(by_alias=True)
                output_result_file(req_id, result)
            else:
                output_result_file(req_id, cluster_response.dict(by_alias=True))
                output_file_name = "{}{}".format("result", req_id)
                json_data = read_tmp_json_file(os.path.join(ParamConstant.RESULT_PATH, output_file_name))
                log.info(f"{output_file_name} content:")
                log.info(json.dumps(json_data, ensure_ascii=False, indent=2))
                return
        except ErrCodeException as err:
            err_dict = json.loads(err.error_message)
            result = ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                  body_err=err_dict.get("errorCode"),
                                  message=err_dict.get("errorCode").value).dict(by_alias=True)
            output_result_file(req_id, result)
            log.error(f"Action query_cluster failed.{err}")
        except HTTPError as err:
            output_result_file(req_id, ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                                    body_err=ErrorCode.AUTH_FAILED,
                                                    message=ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT.value)
                               .dict(by_alias=True))
            log.error(f"Action query_cluster HTTPError failed.{err}")
        except MaxRetryError as err:
            output_result_file(req_id, ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                                    body_err=ErrorCode.AUTH_FAILED,
                                                    message=ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT.value)
                               .dict(by_alias=True))
            log.error(f"Action query_cluster MaxRetryError failed.{err}")
        except Exception as exception_str:
            output_result_file(req_id, ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                                    body_err=ErrorCode.ERROR_AGENT_INTERNAL_ERROR,
                                                    message="OPERATION_FAILED").dict(by_alias=True))
            log.error(f"Action query_cluster Exception failed.{exception_str}")
        finally:
            scp_info.clean_auth_info()

    @exter_attack
    def list_application_resource(req_id, job_id, sub_id, std_in):
        scp_info = ResourcePara(req_id, job_id, sub_id)
        auth_info = scp_info.get_auth_info()
        scp_client = SCPAPIClient(req_id, auth_info)
        result_path = os.path.join(ParamConstant.RESULT_PATH, f"result{req_id}")
        page_no, page_size = scp_info.get_pages_info()
        resource_kind = scp_info.get_resource_type()
        response_data = {}
        try:
            log.info(f"start list resource with {resource_kind}")
            if resource_kind == HCISubType.SUBTYPE_HOSTPOOL:
                az_list, total = scp_client.list_all_azs(page_no, page_size)
                response_data = ListResRespApi.build_hostpool_resp(az_list, 
                                                                   scp_info, 
                                                                   HCISubType.SUBTYPE_HCI, 
                                                                   resource_kind,
                                                                   total)
            elif resource_kind == HCISubType.SUBTYPE_HOST:
                host_list, total = scp_client.list_all_hosts(page_no, page_size)
                az_list, _ = scp_client.list_all_azs()
                response_data = ListResRespApi.build_host_resp(az_list,
                                                               host_list,
                                                               scp_info,
                                                               HCISubType.SUBTYPE_HCI,
                                                               resource_kind,
                                                               total)
            elif resource_kind == HCISubType.SUBTYPE_VM:
                vm_list, total = scp_client.list_all_vms(page_no, page_size)
                response_data = ListResRespApi.build_vm_resp(vm_list,
                                                             scp_info,
                                                             HCISubType.SUBTYPE_HCI,
                                                             resource_kind,
                                                             total)
            elif resource_kind == HCISubType.SUBTYPE_DISK:
                vm_id = scp_info.get_uuid()
                vm_info = scp_client.list_vm_info(vm_id)
                response_data = ListResRespApi.build_vminfo_resp(vm_info,
                                                                 scp_info,
                                                                 HCISubType.SUBTYPE_HCI,
                                                                 resource_kind)
            elif resource_kind == HCISubType.SUBTYPE_STORAGEPOOL:
                storage_info, _ = scp_client.list_all_storage(page_no, page_size)
                az_list, _ = scp_client.list_all_azs()
                az_id = scp_info.get_parent_id(0)
                storage_tag_info = scp_client.list_all_storage_tags(az_id)
                response_data = ListResRespApi.build_storage_resp(scp_info,
                                                                  az_list,
                                                                storage_info,
                                                                storage_tag_info,
                                                                HCISubType.SUBTYPE_HCI,
                                                                resource_kind)
            elif resource_kind == HCISubType.SUBTYPE_PORTGRP:
                bvswitch_info, _ = scp_client.list_all_bvswitch(page_no, page_size)
                az_list, _ = scp_client.list_all_azs()
                az_id = scp_info.get_parent_id(0)
                response_data = ListResRespApi.build_portgrp_resp(scp_info, 
                                                                  az_id,
                                                                  az_list,
                                                                  bvswitch_info,
                                                                  HCISubType.SUBTYPE_HCI,
                                                                  resource_kind)
            else:
                log.info("list resource with wrong subtype")
                body_err_code = ErrorCode.OPERATION_FAILED
                err_code = ErrorCode.OPERATION_FAILED
                err_msg = "Action list source type wrong."
                response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.info(f"list_application_resource completed req:{req_id}, response:{response_data}")
        except ErrCodeException as err:
            body_err_code = err.error_code
            err_code = err.error_code
            err_msg = err.error_message
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.exception(f"Action list resource ErrCodeException failed.{err}")
        except HTTPError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action list resource HTTPError failed."
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.exception(f"Action list resource HTTPError failed.{err}")
        except MaxRetryError as err:
            body_err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_code = ErrorCode.ERROR_NETWORK_CONNECT_TIMEOUT
            err_msg = "Action list resource MaxRetryError failed."
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.exception(f"Action list resource MaxRetryError failed.{err}")
        except Exception as e:
            body_err_code = ErrorCode.SCP_API_FAILED
            err_code = ErrorCode.SCP_API_FAILED
            err_msg = f"Action list resource unknown error:{e}"
            response_data = {"code": err_code, "bodyErr": body_err_code, "message": err_msg}
            log.exception(f"Action list resource unknown error:{e}")
        finally:
            exec_overwrite_file(result_path, response_data)
            scp_info.clean_auth_info()