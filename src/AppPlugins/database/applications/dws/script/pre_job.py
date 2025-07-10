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

import sys

from dws.commons.common import log
from common.util.check_utils import is_valid_id
from common.common import exter_attack
from common.logger import process_string, SENSITIVE_WORDS
from dws.backup.cluster_backup import ClusterBackup
from dws.commons.dws_param_parse import DwsParamParse
from dws.commons.job_info import JobInfo
from dws.commons.parse_param import parse_param_with_jsonschema


@exter_attack
def do_exec(pid):
    log.info(f"Enter, pid:{pid}")
    param = parse_param_with_jsonschema(pid)

    job_info = JobInfo(pid=pid,
                       usr=DwsParamParse.get_user_name(param),
                       env_path=DwsParamParse.get_env_path(param),
                       job_id=DwsParamParse.get_job_id(param),
                       copy_id=DwsParamParse.get_copy_id(param),
                       backup_type=DwsParamParse.get_type(param),
                       backup_tool_type=DwsParamParse.get_backup_tool_type(param),
                       cache_path=DwsParamParse.get_cache_path(param),
                       meta_path=DwsParamParse.get_meta_path(param),
                       data_reps=DwsParamParse.get_data_reps(param),
                       nodes=DwsParamParse.get_nodes(param),
                       cluster_agents=DwsParamParse.get_cluster_agents(param),
                       pro_obj=DwsParamParse.get_protect_obj(param),
                       host_agents=DwsParamParse.get_host_agents(param))
    log.info(f'job_info: {process_string(job_info.__str__(), SENSITIVE_WORDS)}')

    try:
        if not ClusterBackup(pid).pre_backup(job_info):
            log.error(f"Pre backup failed, {job_info.log_format()}")
            return False
    except Exception as err_str:
        log.error(f"Pre backup failed, {err_str}, {job_info.log_format()}")
        return False

    log.info(f'Pre backup suc, pid: {pid}, {job_info.log_format()}')
    return True


if __name__ == '__main__':
    # 备份前置任务
    if len(sys.argv) < 3:
        log.error("Param is wrong.")
        sys.exit(1)

    if not is_valid_id(sys.argv[1]):
        log.warn(f"pid is invalid")
        sys.exit(1)
    try:
        do_exec(sys.argv[1])
    except Exception as err:
        log.error(f"Err: {err}, pid: {sys.argv[1]}")
        sys.exit(1)
    sys.exit(0)
