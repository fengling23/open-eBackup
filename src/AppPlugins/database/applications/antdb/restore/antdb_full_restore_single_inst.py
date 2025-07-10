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

from antdb.common.const import RestoreAction
from antdb.common.error_code import ErrorCode
from antdb.common.models import RestoreConfigParam, RestoreProgress
from antdb.common.util.antdb_common_utils import AntDBCommonUtils
from antdb.common.util.antdb_decorators import restore_exception_decorator
from antdb.restore.antdb_restore_base import AntDBRestoreBase
from antdb.restore.antdb_restore_service import AntDBRestoreService
from common.const import RepositoryDataTypeEnum, ExecuteResultEnum
from common.logger import Logger
from common.util.cmd_utils import get_livemount_path

LOGGER = Logger().get_logger("antdb.log")


class SingleInstFullRestore(AntDBRestoreBase):
    """Antdb全量副本恢复任务执行类
    """

    def __init__(self, pid, job_id, sub_job_id, param_dict):
        super().__init__(pid, job_id, sub_job_id, param_dict)

    @restore_exception_decorator
    def exec_pre_task(self):
        """执行前置任务
        """
        super(SingleInstFullRestore, self).exec_pre_task()

    def exec_pre_subtask(self):
        pass

    @restore_exception_decorator
    def exec_restore_subtask(self):
        """执行任务
        """
        LOGGER.info("Start executing restore task of full copy ...")
        cache_path = AntDBRestoreService.get_cache_mount_path(self.param_dict)

        # 1.清空目标实例data目录
        tgt_install_path, tgt_data_path = AntDBRestoreService.get_db_install_and_data_path(self.param_dict)
        AntDBRestoreService.backup_conf_file(tgt_data_path, self.job_id)
        AntDBRestoreService.cleanup_archive_after_restore(self.param_dict)
        AntDBRestoreService.clear_data_dir(AntDBRestoreService.parse_os_user(self.param_dict), tgt_data_path)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=5, message="delete data dir ok"))
        # 1.1 清空目标实例的table space目录
        job_dict = self.param_dict.get("job", {})
        copy_mount_path = AntDBRestoreService.get_copy_mount_paths(
            AntDBRestoreService.parse_copies(job_dict)[0], RepositoryDataTypeEnum.DATA_REPOSITORY.value)[0]
        copy_mount_path = get_livemount_path(self.job_id, copy_mount_path)
        AntDBRestoreService.clear_table_space_dir(copy_mount_path=copy_mount_path)

        # 2.恢复全量副本数据到目标实例
        tgt_obj_extend_info_dict = job_dict.get("targetObject", {}).get("extendInfo", {})
        tgt_db_os_user = tgt_obj_extend_info_dict.get("osUsername", "")
        AntDBRestoreService.change_owner_of_download_data(self.param_dict, copy_mount_path)
        AntDBRestoreService.restore_data(cache_path, copy_mount_path,
                                         tgt_data_path, job_id=self.job_id)
        AntDBRestoreService.restore_conf_file(tgt_data_path, self.job_id)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=72, message="restore data ok"))

        # 3.清空目标实例archive_status目录
        AntDBRestoreService.clear_archive_status_dir(tgt_obj_extend_info_dict.get("version", ""), tgt_data_path)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=73, message="clear archive_status dir ok"))

        # 4.删除目标实例无用的文件
        AntDBRestoreService.delete_useless_files_of_data_dir(tgt_data_path)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=74, message="delete useless files of data ok"))

        # 5.配置恢复命令
        tgt_archive_path = AntDBCommonUtils.get_archive_path_offline(tgt_data_path)
        cfg_param = RestoreConfigParam(
            system_user=tgt_db_os_user, target_version=tgt_obj_extend_info_dict.get("version", ""),
            target_install_path=tgt_install_path, target_data_path=tgt_data_path, target_archive_path=tgt_archive_path,
            is_cluster=False)
        AntDBRestoreService.set_recovery_conf_file(cache_path, cfg_param)

        # 6.启动数据库实例
        AntDBCommonUtils.start_antdb_database(tgt_db_os_user, tgt_install_path, tgt_data_path)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=90, message="start database ok"))

        # 7.检查数据库实例是否启动成功
        is_running = AntDBCommonUtils.is_db_running(tgt_db_os_user, tgt_install_path, tgt_data_path)
        if not is_running:
            AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                                 RestoreProgress(progress=95, message="database run failed"))
            AntDBRestoreService.record_task_result(self.pid, "The target instance is not running after restore.",
                                                   err_code=ErrorCode.DB_STATUS_ERR_AFTER_RESTORE)
            return
        AntDBRestoreService.cleanup_archive_after_restore(self.param_dict)
        AntDBRestoreService.reset_recovery_config(tgt_obj_extend_info_dict.get("version", ""), tgt_data_path, "")
        LOGGER.info("Execute restore task of full copy success.")
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=100, message="completed"))
        AntDBRestoreService.record_task_result(self.pid, "Executing restore task success",
                                               code=ExecuteResultEnum.SUCCESS.value)

    def exec_post_subtask(self):
        pass

    @restore_exception_decorator
    def exec_post_task(self):
        """执行后置任务
        """
        LOGGER.info("Start executing restore post ...")
        cache_path = AntDBRestoreService.get_cache_mount_path(self.param_dict)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_POST,
                                             RestoreProgress(progress=0, message="begin"))

        # 恢复后清理data目录无用文件
        _, tgt_data_path = AntDBRestoreService.get_db_install_and_data_path(self.param_dict)
        AntDBRestoreService.delete_useless_files_of_data_dir(tgt_data_path, before_restore=False)
        AntDBRestoreService.delete_useless_bak_files(tgt_data_path, self.job_id)

        LOGGER.info("Execute restore post task success.")
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_POST,
                                             RestoreProgress(progress=100, message="completed"))
        AntDBRestoreService.record_task_result(self.pid, "Execute restore post task success",
                                               code=ExecuteResultEnum.SUCCESS.value)

    @restore_exception_decorator
    def abort_task(self):
        """中止任务
        """
        super(SingleInstFullRestore, self).abort_task()
