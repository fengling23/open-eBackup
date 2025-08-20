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

from common.common import exter_attack, output_result_file, report_job_details
from common.common_models import SubJobDetails, LogDetail
from common.common_models import ActionResult
from common.const import ExecuteResultEnum, SubJobStatusEnum
from demo.demodb.common.log import log
from typing import List
from pydantic import BaseModel, Field

class Resource(BaseModel):
    id: str = Field(default=None, description='id')
    name: str = Field(default=None, description='name')
    type: str = Field(default=None, description='type')
    sub_type: str = Field(default=None, description='subType', alias='subType')
    parent_id: str = Field(default=None, description='parentId', alias='parentId')
    parent_name: str = Field(default=None, description='parentName', alias='parentName')
    extend_info: dict = Field(None, description='extend_info', alias='extendInfo')

class ListAppV2Response(BaseModel):
    resource_list: List[Resource] = Field(default=[], description='resource list', alias='resourceList')
    page_no: int = Field(default=0, description='页号', alias='pageNo')
    pages: int = Field(default=1, description='总页数')
    page_size: int = Field(default=200, description='页大小', alias='pageSize')
    total: int = Field(default=0, description='总大小')

class ResourceAbility:
    def check_application(req_id, job_id, sub_id, data):
        """
        req_id: 请求id
        job_id: 任务id
        sub_id: 子任务id
        data:
        通用接口: 检查项目连通性
        """
        log.info(f"step 1-1: Start to check application.")
        ## 构建返回文件，demo默认返回操作成功
        check_output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        log.info(f"req id is {req_id} job_id is {job_id}")
        output_result_file(req_id, check_output.dict(by_alias=True))
        log.info(f"step 1-1: end to check application.")
        return True

    def query_cluster(req_id, job_id, sub_id, data):
        """
        req_id: 请求id
        job_id: 任务id
        sub_id: 子任务id
        data:
        通用接口: 查询项目版本
        """
        log.info(f"step 1-2: start to query_cluster.")
        log_detail = LogDetail(logInfo="plugin_task_subjob_success_label",
                               logLevel=1)
        report_job_details(req_id,
                           SubJobDetails(taskId=job_id, subTaskId=sub_id, progress=100, logDetail=[log_detail],
                                         taskStatus=SubJobStatusEnum.COMPLETED.value))
        log.info(f"step 1-2: end to query_cluster.")
        return True

    def list_application_v2(req_id, job_id, sub_id, data):
        """
        req_id: 请求id
        job_id: 任务id
        sub_id: 子任务id
        data:
        通用接口: 查询实例列表
        """
        log.info(f"step 1-3: start to list application v2.")
        check_output = ActionResult(code=ExecuteResultEnum.SUCCESS)
        response = ListAppV2Response()
        response.total = 1
        output_result_file(req_id, response.dict(by_alias=True))
        log.info(f"step 1-3: end to list application v2.")
        return True
