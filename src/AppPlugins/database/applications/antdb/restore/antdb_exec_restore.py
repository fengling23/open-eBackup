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

from antdb.common.const import AntDBConst, RestoreAction, RestoreSubJob
from antdb.common.models import RestoreProgress
from antdb.common.util.antdb_common_utils import AntDBCommonUtils
from antdb.common.util.antdb_param import JsonParam
from antdb.restore.antdb_full_restore_cluster_inst import ClusterInstFullRestore
from antdb.restore.antdb_full_restore_single_inst import SingleInstFullRestore
from antdb.restore.antdb_pit_restore_cluster_inst import ClusterInstPitRestore
from antdb.restore.antdb_pit_restore_single_inst import SingleInstPitRestore
from antdb.restore.antdb_restore_service import AntDBRestoreService
from common import cleaner
from common.common import exter_attack
from common.common_models import LogDetail, SubJobDetails
from common.const import ExecuteResultEnum, SysData, ReportDBLabel, SubJobStatusEnum
from common.logger import Logger
from common.util.check_utils import is_valid_id

LOGGER = Logger().get_logger(filename="antdb.log")


@exter_attack
def distribute_task(task_name, pid, job_id, param_dict, sub_job_id=None):
    # 拆分恢复子任务（集群）
    if task_name == "RestoreGenSubJob":
        LOGGER.info(f"[param]RestoreGenSubJob param: {param_dict}")
        AntDBRestoreService.gen_sub_job(pid, job_id, param_dict)
        return
    restore_timestamp = param_dict.get("job", {}).get("extendInfo", {}).get("restoreTimestamp")
    # 按时间点恢复
    if restore_timestamp:
        LOGGER.info(f"The current task is point-in-time recovery, restore time stamp: {restore_timestamp}.")
        if AntDBRestoreService.is_restore_cluster(param_dict):
            antdb_restore_base_inst = ClusterInstPitRestore(pid, job_id, sub_job_id, param_dict)
        else:
            antdb_restore_base_inst = SingleInstPitRestore(pid, job_id, sub_job_id, param_dict)
    else:
        LOGGER.info(f"The current task is not point-in-time recovery.")
        if AntDBRestoreService.is_restore_cluster(param_dict):
            antdb_restore_base_inst = ClusterInstFullRestore(pid, job_id, sub_job_id, param_dict)
        else:
            antdb_restore_base_inst = SingleInstFullRestore(pid, job_id, sub_job_id, param_dict)
    cache_path = AntDBRestoreService.get_cache_mount_path(param_dict)
    if task_name == "RestorePrerequisite":
        LOGGER.info(f"[param]RestorePrerequisite param: {param_dict}")
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_PRE,
                                             RestoreProgress(progress=1, message="restore pre task started"))
        process_restore_pre_task(param_dict, antdb_restore_base_inst)
    elif task_name == "Restore":
        LOGGER.info(f"[param]Restore param: {param_dict}")
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=1, message="restore task started"))
        process_restore_task(pid, param_dict, cache_path, antdb_restore_base_inst)
    elif task_name == "RestorePostJob":
        LOGGER.info(f"[param]RestorePostJob param: {param_dict}")
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_POST,
                                             RestoreProgress(progress=1, message="restore post task started"))
        antdb_restore_base_inst.exec_post_task()
    else:
        LOGGER.error(f"Unsupported job action param: {task_name}, pid: {pid}, job_id: {job_id}, "
                     f"sub_job_id: {sub_job_id}")
        err_msg = f"Unsupported job action param: {task_name}."
        AntDBRestoreService.record_task_result(pid, err_msg, code=ExecuteResultEnum.INTERNAL_ERROR.value)


def process_restore_task(pid, param_dict, cache_path, antdb_restore_base_inst):
    # 主动上报开始执行恢复子任务label
    log_detail = LogDetail(logInfo=ReportDBLabel.RESTORE_SUB_START_COPY,
                           logInfoParam=[antdb_restore_base_inst.sub_job_id],
                           logLevel=1)
    AntDBCommonUtils.report_job_details(pid, SubJobDetails(taskId=antdb_restore_base_inst.job_id,
                                                           subTaskId=antdb_restore_base_inst.sub_job_id, progress=100,
                                                           logDetail=[log_detail],
                                                           taskStatus=SubJobStatusEnum.RUNNING.value).dict(
        by_alias=True))
    if AntDBRestoreService.is_restore_cluster(param_dict):
        # 根据子任务名称执行任务
        sub_job_name = ""
        if "subJob" in param_dict:
            sub_job_name = param_dict.get("subJob", {}).get("jobName")
        LOGGER.info(f"Target instance is cluster when executing restore job, pid: {pid}, "
                    f"sub_job_name: {sub_job_name}.")
        if sub_job_name == RestoreSubJob.PREPARE:
            antdb_restore_base_inst.exec_pre_subtask()
        elif sub_job_name == RestoreSubJob.RESTORE:
            antdb_restore_base_inst.exec_restore_subtask()
        elif sub_job_name == RestoreSubJob.POST:
            antdb_restore_base_inst.exec_post_subtask()
        else:
            LOGGER.error(f"Unsupported sub job name: {sub_job_name} for cluster instance recovery, pid: {pid}, "
                         f"job_id: {antdb_restore_base_inst.job_id}, sub_job_id: {antdb_restore_base_inst.sub_job_id}")
            AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_PRE,
                                                 RestoreProgress(progress=1, message="failed"))
            err_msg = f"Unsupported sub job name: {sub_job_name} for cluster instance recovery."
            AntDBRestoreService.record_task_result(pid, err_msg, code=ExecuteResultEnum.INTERNAL_ERROR.value)
    else:
        antdb_restore_base_inst.exec_restore_subtask()


def process_restore_pre_task(param_dict, antdb_restore_base_inst):
    if not AntDBRestoreService.is_restore_cluster(param_dict):
        antdb_restore_base_inst.exec_pre_task()
    else:
        cache_path = AntDBRestoreService.get_cache_mount_path(param_dict)
        LOGGER.info(f"Execute restore prerequisite task success")
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_PRE,
                                             RestoreProgress(progress=100, message="completed"))


@exter_attack
def main():
    args = sys.argv[1:]
    for line in sys.stdin:
        SysData.SYS_STDIN = line
        break
    # 参数个数为3或者4
    if len(args) not in (3, 4):
        LOGGER.error(f"Param number error! Arguments: {args}")
        return 1
    task_name, pid, job_id = args[0], args[1], args[2]
    input_sub_job_id = args[3] if len(args) == 4 else None
    # 校验pid,job_id,input_sub_job_id
    if not is_valid_id(pid):
        LOGGER.warn(f'pid is invalid!')
        sys.exit(1)
    if not is_valid_id(job_id):
        LOGGER.warn(f'job_id is invalid!')
        sys.exit(1)
    if input_sub_job_id is not None:
        if not is_valid_id(input_sub_job_id):
            LOGGER.warn(f'sub_job_id is invalid!')
            sys.exit(1)
    LOGGER.info(f"Start executing task, task name: {task_name}, pid: {pid}, job_id: {job_id}, "
                f"sub_job_id: {input_sub_job_id}.")
    try:
        param_dict = JsonParam.parse_param_with_jsonschema(pid)
    except Exception:
        LOGGER.exception(f"Parse param file failed, task name: {task_name}, pid: {pid}.")
        err_msg = "Parse parameter file failed."
        AntDBRestoreService.record_task_result(pid, err_msg, code=ExecuteResultEnum.INTERNAL_ERROR.value)
        return 1

    if task_name in AntDBConst.RESTORE_PROGRESS_ACTIONS:
        try:
            AntDBRestoreService.report_progress(task_name, pid, job_id, param_dict, sub_job_id=input_sub_job_id)
        except Exception:
            LOGGER.exception(f"[query]Query task progress failed. Task Name: {task_name}, Pid: {pid}, "
                             f"Job ID: {job_id}, Sub Job ID: {input_sub_job_id}.")
            return 1
    else:
        try:
            distribute_task(task_name, pid, job_id, param_dict, sub_job_id=input_sub_job_id)
        except Exception:
            LOGGER.exception(f"Distribute restore task failed. Task Name: {task_name}, Pid: {pid}, Job ID: {job_id}, "
                             f"Sub Job ID: {input_sub_job_id}.")
            return 1
    LOGGER.info(f"Execute task success. Task Name: {task_name}, Pid: {pid}, Job ID: {job_id}, "
                f"Sub Job ID: {input_sub_job_id}.")
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    finally:
        cleaner.clear(SysData.SYS_STDIN)
        LOGGER.debug('Clear environment variables successfully.')
