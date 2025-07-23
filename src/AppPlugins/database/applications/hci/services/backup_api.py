from common.exception.common_exception import ErrCodeException
from common.const import ParamConstant
from common.const import ExecuteResultEnum
from common.util.exec_utils import exec_overwrite_file
from common.common import output_result_file, output_execution_result_ex, report_job_details
from common.common_models import ActionResult, SubJobDetails, LogDetail
from requests.exceptions import HTTPError
from urllib3.exceptions import MaxRetryError
from hci.common.scp_client import SCPAPIClient
from hci.common.error_code import ErrorCode
from hci.services.resource import ResourceSCP
from hci.logger import log
from hci.services.resource_api import SCPResourceAPI

class BackupApi:
    def __init__(self):
        pass

    @exter_attack
    def allow_backup_in_local_node(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 1: execute allow_backup_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        SCPResourceAPI.check_application(req_id, job_id, sub_job_id, std_in)

    @exter_attack
    def check_backup_job_type(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 2: start execute check_backup_job_type, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_job_id}')
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        try:
            if not scp_info.check_backup_job_type():
                log.error(f"Step 2: execute check_backup_job_type interface failed")
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR,
                                                        message=ErrorCode.PARAM_FAILED.value).dict(by_alias=True))
            else:
                output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))
                log.info(f"Step 2: execute check_backup_job_type interface success")
        finally:
            scp_info.clean_auth_info()

    def query_job_permission(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 3: execute query_job_permission, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        output_result_file(req_id, ActionResult(code=ExecuteResultEnum.SUCCESS).dict(by_alias=True))
        log.info(f"Step 3: execute query_job_permission interface success")

    @exter_attack
    def backup_prerequisite(req_id, job_id, sub_job_id, std_in):
        log.info(f'Step 4: execute backup prepare, jod id: {job_id}.')
        response = ActionResponse()
        output_result_file(req_id, response.dict(by_alias=True))
        log_detail = LogDetail(logInfo="plugin_execute_prerequisit_task_success_label",
                                logLevel=DBLogLevel.INFO.value)
        sub_dict = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, logDetail=[log_detail],
                                 taskStatus=SubJobStatusEnum.COMPLETED.value)
        report_job_details(req_id, sub_dict)
        log.info(f"execute backup_prerequisite interface success,job_id:{job_id}")

    @exter_attack
    def backup_prerequisite_progress(req_id, job_id, sub_id):
        """
        功能描述：备份前置任务进度上报
        参数：
        @req_id： 请求ID
        @job_id： 主任务任务ID
        @sub_id： 子任务ID
        返回值：
        """
        log.info(
            f'Start execute backup_prerequisite_job_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}.')
        progress = SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100,
                                 taskStatus=SubJobStatusEnum.COMPLETED.value)
        output_result_file(req_id, progress.dict(by_alias=True))

    @exter_attack
    def backup_gen_sub_job(req_id, job_id, sub_job_id, std_in):
        log.info(
            f'Step 5: execute backup_gen_sub_job, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')
        sub_job_array = []
        scp_info = ResourceSCP(req_id, job_id, sub_job_id)
        try:
            
            sub_job = scp_info.get_sub_job()
            sub_job_array.append(sub_job)
            log.debug(f"Sub_job arrary!:{sub_job_array}")
            output_result_file(req_id, sub_job_array)
            log.info(f"step 5: execute backup_gen_sub_job interface success")
        finally:
            scp_info.clean_auth_info()

