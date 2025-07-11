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

from antdb.backup.antdb_backup import AntDBBackup
from antdb.common.const import ErrorCode, JobType
from antdb.common.util.antdb_param import JsonParam
from common import cleaner
from common.common import output_result_file
from common.common_models import ActionResult
from common.const import ExecuteResultEnum, SysData
from common.logger import Logger
from common.util.check_utils import is_valid_id

LOGGER = Logger().get_logger("antdb.log")


def exec_backup_task(command, pid, job_id, sub_job_id):
    try:
        param_dict = JsonParam.parse_param_with_jsonschema(pid)
    except Exception:
        LOGGER.exception(f"Failed to parse param file, job id: {job_id}.")
        output = ActionResult(code=ExecuteResultEnum.INTERNAL_ERROR.value,
                              body_err=ErrorCode.PLUGIN_CANNOT_BACKUP_ERR.value,
                              message="Failed to parse param file.")
        output_result_file(pid, output.dict(by_alias=True))
        return
    antdb_backup = AntDBBackup(pid, job_id, sub_job_id, param_dict)

    func_dict = {
        "AllowBackupInLocalNode": antdb_backup.allow_backup_in_local_node,
        "QueryJobPermission": antdb_backup.query_job_permission,
        "CheckBackupJobType": antdb_backup.check_backup_job_type,
        "BackupPrerequisite": antdb_backup.backup_prerequisite,
        "BackupPrerequisiteProgress": antdb_backup.query_prerequisite_progress,
        "Backup": antdb_backup.backup,
        "BackupProgress": antdb_backup.query_backup_progress,
        "BackupPostJob": antdb_backup.backup_post_job,
        "BackupPostJobProgress": antdb_backup.query_post_job_progress,
        "QueryBackupCopy": antdb_backup.query_backup_copy,
        "AbortJob": antdb_backup.abort_job,
        "AbortJobProgress": antdb_backup.query_abort_job_progress,
        "QueryScanRepositories": antdb_backup.query_scan_repositories
    }
    backup_func = func_dict.get(command)
    if not backup_func:
        LOGGER.error(f"Cannot found cmd, job id: {job_id}.")
        return
    LOGGER.info(f"Started to Exec task {command}, job id: {job_id}.")
    result = backup_func()
    if not result:
        LOGGER.error(f"Failed to Exec task {command}, job id: {job_id}.")
        output = antdb_backup.get_action_result()
    else:
        LOGGER.info(f"Succeed to Exec task {command}, job id: {job_id}.")
        output = ActionResult(code=ExecuteResultEnum.SUCCESS.value)
    if command not in [JobType.QUERY_BACKUP_COPY, JobType.QUERY_JOB_PERMISSION,
                       JobType.QUERY_SCAN_REPOSITORIES] and not command.endswith("Progress"):
        output_result_file(pid, output.dict(by_alias=True))


if __name__ == '__main__':
    args = sys.argv[1:]
    for line in sys.stdin:
        SysData.SYS_STDIN = line
        break
    if len(args) < 2 or len(args) > 4:
        LOGGER.error(f"Param error, the number of parameters is {len(args)}, args: {args}.")
        sys.exit(ErrorCode.INVALID_PARAMETER_ERR.value)
    JOB_ID = ""
    if len(args) > 2:
        JOB_ID = args[2]
    SUB_JOB_ID = ""
    if len(args) > 3:
        SUB_JOB_ID = args[3]
    # 校验pid,job_id,sub_job_id
    if not is_valid_id(args[1]):
        LOGGER.warn(f'pid is invalid!')
        sys.exit(1)
    if not is_valid_id(JOB_ID):
        LOGGER.warn(f'job_id is invalid!')
        sys.exit(1)
    if not is_valid_id(SUB_JOB_ID):
        LOGGER.warn(f'sub_job_id is invalid!')
        sys.exit(1)
    try:
        exec_backup_task(args[0], args[1], JOB_ID, SUB_JOB_ID)
    except Exception as err:
        LOGGER.error(f"Exec command error: {err}, job id: {JOB_ID}.")
        sys.exit(ErrorCode.INVALID_PARAMETER_ERR.value)
    finally:
        cleaner.clear(SysData.SYS_STDIN)
        LOGGER.info('Clearing data successfully')
