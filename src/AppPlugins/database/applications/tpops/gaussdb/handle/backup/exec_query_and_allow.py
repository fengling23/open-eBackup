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
from common.common_models import ActionResult
from common.const import ExecuteResultEnum
from tpops.gaussdb.common.const import EnvName


def allow_in_local(pid):
    EnvName.IAM_USERNAME = "job_protectEnv_auth_authKey"
    EnvName.IAM_PASSWORD = "job_protectEnv_auth_authPwd"
    output = ActionResult(code=ExecuteResultEnum.SUCCESS)
    output_result_file(pid, output.dict(by_alias=True))
    return ExecuteResultEnum.SUCCESS