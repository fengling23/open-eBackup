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

from typing import Dict
from pydantic import BaseModel, Field


class LogRestoreParam(BaseModel):
    user_name: str = Field(description="用户")
    db_name: str = Field(description="数据库名称")
    full_restore_db_cmd: str = Field(description="全量恢复命令")
    convert_full: bool = Field(False, description="是否转全量")
    restore_time: str = Field(None, description="恢复时间点")
