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

import grp
import pwd

from informix.comm.comm import identify_env_user
from informix.comm.common_models import QueryPermissionModel
from informix.comm.const import AllStepEnum, InformixInfo
from informix.job_manager import JobManager
from informix.service.BaseService import MetaService


class JobPermission(MetaService):
    def __init__(self, job_manager, param_dict):
        super().__init__(job_manager, param_dict)
        self.db_user = identify_env_user() if identify_env_user() else InformixInfo.INFORMIX_USER

    def query_job_permission(self):
        group_id = pwd.getpwnam(self.db_user).pw_gid
        group_name = grp.getgrgid(group_id).gr_name
        permission = QueryPermissionModel(
            user=self.db_user,
            group=group_name,
            file_mode='0755'
        )
        self.job_manager.update(permission.dict(by_alias=True))

    def gen_param_obj(self):
        pass

    def get_steps(self):
        pass


@JobManager.register(AllStepEnum.QUERY_JOB_PERMISSION)
class QueryJobPermission(JobPermission):
    def __init__(self, job_manager, param_dict):
        super().__init__(job_manager, param_dict)
        self.need_report = False

    def get_steps(self):
        steps = [self.query_job_permission]
        return steps

    def gen_param_obj(self):
        pass
