#
# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at
# http://mozilla.org/MPL/2.0/.
#
# Copyright (c) [2024] Huawei Technologies Co.,Ltd.
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
#

from common.common import output_result_file
from common.common_models import ActionResult, SubJobDetails
from common.const import ExecuteResultEnum, CMDResult, SubJobStatusEnum
from common.common_models import SubJobDetails, LogDetail
from demo.demodb.common.const import ActionResponse
from demo.demodb.common.log import log

class DemoDBBackupService(object):
    """
    备份任务相关接口
    """

    @staticmethod
    def allow_backup_in_local_node(req_id, job_id, sub_job_id):
        """
        功能描述：是否允许本地运行, 业务目前不需要实现, 主任务执行
        参数：
        @req_id： 请求ID
        @job_id： 主任务任务ID
        @sub_job_id： 子任务ID
        返回值：
        """
        log.info(
            f'step 1: execute allow_backup_in_local_node, req_id: {req_id}, job_id: {job_id}, sub_job_id: {sub_job_id}')

        response = ActionResponse(code=ExecuteResultEnum.SUCCESS)
        output_result_file(req_id, response.dict(by_alias=True))
        log.info(f"step 1: execute AllowBackupInLocalNode interface success")
        return True

    @staticmethod
    def check_backup_job_type(req_id, job_id, sub_id, json):
        """
        功能描述：检查增量备份是否转全量
        参数：
        """
        log.info("step2-2 start to check backup job type")
        return True

    @staticmethod
    def check_backup_job_type(req_id, job_id, sub_id, json_param):
        """
        功能描述：检查增量备份是否转全量
        参数：
        @req_id： 请求ID
        @job_id： 主任务任务ID
        返回值：
        """
        log.info(
            f'step 2-1: start execute backup_gen_sub_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        response = ActionResponse(code=ExecuteResultEnum.SUCCESS)
        output_result_file(req_id, response.dict(by_alias=True))
        log.info(f'end to check_backup_job_type')
        return True

    @staticmethod
    def query_backup_copy(req_id, job_id, sub_job_id):
        log.info(f'execute to query_backup_copy, pid: {req_id}, job_id: {job_id}, sub_job_id {sub_job_id}')
        """
        功能描述： 获取副本信息
        参数：
        @job_info：JobInfo 任务相关信息
        """
        log.info(f'begin to query_backup_copy')
        copy_id = ""
        nodes = []
        ## 从pm抄过来 仓库路径 remotePath 字段 data仓
        #output_result_file(req_id, copy_info)
        log_detail = LogDetail(logInfo="plugin_task_subjob_success_label", logInfoParam=[sub_job_id], logLevel=1)
        #report_job_details(req_id, SubJobDetails(taskId=job_id, subTaskId=sub_job_id, progress=100,
        #                                         logDetail=[log_detail],
        #                                         taskStatus=SubJobStatusEnum.COMPLETED.value).dict(by_alias=True))
        log.info(f'end to query_backup_copy')
        return True

    @staticmethod
    def backup_pre_job(req_id, job_id, sub_id, json_param):
        """
        功能描述：备份前置任务, 主任务执行, 检查参数是否符合要求, 配置roach映射关系
        参数：
         @req_id： 请求ID
         @job_id： 主任务任务ID
        返回值：
        """
        log.info(f'step 2-2: execute backup_pre_job,req_id:{req_id} job_id:{job_id}, json_param:{json_param}')
        response = ActionResponse()
        output_result_file(req_id, response.dict(by_alias=True))
        log.info(f'step 2-2: finish to execute backup_pre_job,req_id:{req_id} job_id:{job_id}')
        return True


    @staticmethod
    def backup_prerequisite_progress(req_id, job_id, sub_id, json_param):
        """
        功能描述：备份前置任务进度上报
        参数：
        @req_id： 请求ID
        @job_id： 主任务任务ID
        @sub_id：子任务ID
        返回值：
        """
        log.info(
            f'step 2-2 start execute backup_prerequisite_job_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        ## 写任务进度文件
        progress = 100
        job_status = SubJobStatusEnum.COMPLETED.value
        ## TODO：待确认是否要填充LogDetail参数
        output = SubJobDetails(taskId=job_id, subTaskId=sub_id,
                               taskStatus=job_status, progress=progress)
        output_result_file(req_id, output.dict(by_alias=True))
        return True

    @staticmethod
    def backup_gen_sub_job(req_id, job_id, sub_id, json_param):
        """
        功能描述：划分子任务
        参数：
        @req_id： 请求ID
        @job_id： 主任务任务ID
        @sub_id：子任务ID
        @json: 任务参数
        返回值：
        """
        log.info(
            f'start execute backup_gen_sub_job, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}, '
            f'json_param: {json_param}')
        log.info("step2-4 start to gen_sub_job")
        print(f"Gen sub job")
        log.info("step2-4 end to gen_sub_job")
        return True

    @staticmethod
    def backup_post_job_progress(req_id, job_id, sub_id, json):
        log.info(
            f'start execute backup_post_job_progress, req_id: {req_id}, job_id: {job_id},  sub_id: {sub_id}')
        progress = 100
        job_status = SubJobStatusEnum.COMPLETED.value
        ## TODO：待确认是否要填充LogDetail参数
        output = SubJobDetails(taskId=job_id, subTaskId=sub_id,
                               taskStatus=job_status, progress=progress)
        output_result_file(req_id, output.dict(by_alias=True))
        return ExecuteResultEnum.SUCCESS