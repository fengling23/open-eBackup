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

from common.common import exter_attack, output_result_file
from common.const import ExecuteResultEnum
from demo.demodb.common.const import PermissionInfo, ActionResponse

class JobAbility:
    def __init__(self):
        pass

    def query_job_permission(req_id, job_id, sub_id, data):
        """
        功能描述：查询作业权限的函数
        参数：
        @req_id： 请求ID
        @job_id： 主任务任务ID
        @sub_id： 子任务ID
        @data：
        返回值：
        """
        output = PermissionInfo(user="rdadmin", group="rdadmin", fileMode="770")
        output_result_file(req_id, output.dict(by_alias=True))
        return ExecuteResultEnum.SUCCESS

    