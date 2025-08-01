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

from redis import log
from common.common import output_result_file
from redis.schemas.event_message import CommonBodyErrorResponse


class RedisJobManager:
    @staticmethod
    def pause_job(pid, job_id, sub_job_id):
        log.info(f'pid: {pid}, job id: {job_id}, sub job id: {sub_job_id}, execute pause job')
        response = CommonBodyErrorResponse()
        output_result_file(pid, response.dict(by_alias=True))
