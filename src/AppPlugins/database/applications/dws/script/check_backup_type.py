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
from dws.commons.parse_param import parse_param_with_jsonschema
from common.common import exter_attack
from dws.backup.cluster_backup import ClusterBackup
from dws.commons.dws_param_parse import DwsParamParse
from dws.commons.job_info import JobInfo


@exter_attack
def do_exec(pid):
    param = parse_param_with_jsonschema(pid)

    job_info = JobInfo(pid=pid,
                       usr=DwsParamParse.get_user_name(param),
                       env_path=DwsParamParse.get_env_path(param),
                       copy_id=DwsParamParse.get_copy_id(param),
                       job_id=DwsParamParse.get_job_id(param),
                       sub_job_id=DwsParamParse.get_sub_job_id(param),
                       pro_obj=DwsParamParse.get_protect_obj(param),
                       storage_id=DwsParamParse.get_storage_id(param),
                       metadata_destination=DwsParamParse.get_metadata_destination(param),
                       storage_esn=DwsParamParse.get_esn(param),
                       backup_type=DwsParamParse.get_type(param))
    log.info(f'{job_info}')

    return ClusterBackup(pid).check_backup_type(job_info)


if __name__ == '__main__':
    if not is_valid_id(sys.argv[1]):
        log.warn(f"pid is invalid")
        sys.exit(1)

    try:
        do_exec(sys.argv[1])
    except Exception as err:
        log.error(f"Err: {err}, pid: {sys.argv[1]}")
        sys.exit(1)

    sys.exit(0)
