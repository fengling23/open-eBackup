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
from antdb.common.models import RestoreConfigParam, RestoreProgress
from antdb.common.util.antdb_common_utils import AntDBCommonUtils
from antdb.common.util.antdb_decorators import restore_exception_decorator
from antdb.restore.antdb_cluster_restore_abstract import AntDBClusterRestoreAbstract
from antdb.restore.antdb_restore_service import AntDBRestoreService
from common import cleaner
from common.const import RepositoryDataTypeEnum, ExecuteResultEnum, RoleType
from common.logger import Logger
from common.number_const import NumberConst
from common.parse_parafile import get_env_variable
from common.util.cmd_utils import get_livemount_path

LOGGER = Logger().get_logger("antdb.log")


class ClusterInstFullRestore(AntDBClusterRestoreAbstract):
    """AntDB集群实例全量副本恢复任务执行类
    """

    def __init__(self, pid, job_id, sub_job_id, param_dict):
        super().__init__(pid, job_id, sub_job_id, param_dict)

    def exec_pre_task(self):
        """执行prepare子任务
        """
        pass

    @restore_exception_decorator
    def exec_pre_subtask(self):
        super(ClusterInstFullRestore, self).exec_pre_subtask()

    @restore_exception_decorator
    def exec_restore_subtask(self):
        """执行任务
        """
        node_role = AntDBRestoreService.get_sub_instance_role(self.param_dict)
        LOGGER.info(f"Start executing restore subtask of full copy, node role: {node_role}.")
        # 从节点恢复
        if str(node_role) == str(RoleType.STANDBY.value):
            LOGGER.info("The current node is the standby node.")
            AntDBRestoreService.standby_node_restore(self.pid, self.job_id, self.param_dict)
            return
        cache_path = AntDBRestoreService.get_cache_mount_path(self.param_dict)

        # 1.清空目标实例data目录
        tgt_install_path, tgt_data_path = AntDBRestoreService.get_db_install_and_data_path(self.param_dict)
        AntDBRestoreService.backup_conf_file(tgt_data_path, self.job_id)
        AntDBRestoreService.cleanup_archive_after_restore(self.param_dict)
        AntDBRestoreService.clear_data_dir(AntDBRestoreService.parse_os_user(self.param_dict), tgt_data_path)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=15, message="delete data dir success"))

        # 1.1 清空目标实例的table space目录
        job_dict = self.param_dict.get("job", {})
        copies = AntDBRestoreService.parse_copies(job_dict)
        copy_mount_path = AntDBRestoreService.get_copy_mount_paths(
            copies[0], RepositoryDataTypeEnum.DATA_REPOSITORY.value)[0]
        copy_mount_path = get_livemount_path(self.job_id, copy_mount_path)
        AntDBRestoreService.clear_table_space_dir(copy_mount_path=copy_mount_path)

        # 2.恢复全量副本数据到目标实例
        self.restore_full_data(cache_path, job_dict, tgt_data_path)

        # 3.清空目标实例archive_status目录
        tgt_obj_extend_info_dict = job_dict.get("targetObject", {}).get("extendInfo", {})
        tgt_version = tgt_obj_extend_info_dict.get("version", "")
        AntDBRestoreService.clear_archive_status_dir(tgt_version, tgt_data_path)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=NumberConst.SEVENTY_ONE,
                                                             message="clear archive_status success"))

        # 4.删除目标实例无用的文件
        AntDBRestoreService.delete_useless_files_of_data_dir(tgt_data_path)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=NumberConst.SEVENTY_TWO,
                                                             message="delete useless files success"))

        # 5.配置恢复命令
        self.set_recovery_command_and_start_instance(cache_path, job_dict, node_role)

    def restore_full_data(self, cache_path, job_dict, tgt_data_path):
        copies = AntDBRestoreService.parse_copies(job_dict)
        copy_mount_path = AntDBRestoreService.get_copy_mount_paths(
            copies[0], RepositoryDataTypeEnum.DATA_REPOSITORY.value)[0]
        AntDBRestoreService.change_owner_of_download_data(self.param_dict, copy_mount_path)
        AntDBRestoreService.restore_data(cache_path, copy_mount_path,
                                         tgt_data_path, job_id=self.job_id)
        AntDBRestoreService.restore_conf_file(tgt_data_path, self.job_id)
        AntDBCommonUtils.write_progress_info(
            cache_path, RestoreAction.QUERY_RESTORE,
            RestoreProgress(progress=NumberConst.SEVENTY, message="restore data success"))

    def set_recovery_command_and_start_instance(self, cache_path, job_dict, node_role):
        primary_ip, primary_inst_port = AntDBRestoreService.get_primary_ip_and_instance_port(self.param_dict)
        repl_user = job_dict.get("targetObject", {}).get("auth", {}).get("extendInfo", {}).get("dbStreamRepUser")
        repl_pwd = get_env_variable(f"job_targetObject_auth_extendInfo_dbStreamRepPwd_{self.pid}")
        try:
            cfg_extend_info = {
                "primary_ip": primary_ip,
                "primary_inst_port": primary_inst_port,
                "db_stream_rep_user": repl_user,
                "db_stream_rep_pwd": repl_pwd
            }
            tgt_install_path, tgt_data_path = AntDBRestoreService.get_db_install_and_data_path(self.param_dict)
            tgt_archive_path = AntDBCommonUtils.get_archive_path_offline(tgt_data_path)
            tgt_obj_extend_info_dict = job_dict.get("targetObject", {}).get("extendInfo", {})
            tgt_db_os_user = tgt_obj_extend_info_dict.get("osUsername", "")
            tgt_version = tgt_obj_extend_info_dict.get("version", "")
            cfg_param = RestoreConfigParam(
                system_user=tgt_db_os_user, target_version=tgt_version, target_install_path=tgt_install_path,
                target_data_path=tgt_data_path, target_archive_path=tgt_archive_path, extend_info=cfg_extend_info,
                is_cluster=True
            )
            AntDBRestoreService.set_recovery_conf_file(cache_path, cfg_param, role=node_role)
        finally:
            cleaner.clear(repl_pwd)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE,
                                             RestoreProgress(progress=NumberConst.EIGHTY,
                                                             message="set recovery command success"))
        AntDBRestoreService.start_db_after_restore(self.pid, self.job_id, self.param_dict, cache_path,
                                                   node_role=node_role)

    @restore_exception_decorator
    def exec_post_subtask(self):
        super(ClusterInstFullRestore, self).exec_post_subtask()

    @restore_exception_decorator
    def exec_post_task(self):
        """执行后置任务
        """
        LOGGER.info("Start executing restore post ...")
        cache_path = AntDBRestoreService.get_cache_mount_path(self.param_dict)
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_POST,
                                             RestoreProgress(progress=0, message="begin"))

        LOGGER.info("Execute restore post task success.")
        AntDBCommonUtils.write_progress_info(cache_path, RestoreAction.QUERY_RESTORE_POST,
                                             RestoreProgress(progress=100, message="completed"))
        AntDBRestoreService.record_task_result(self.pid, "Execute restore post task success",
                                               code=ExecuteResultEnum.SUCCESS.value)

    def abort_task(self):
        """中止任务
        """
        super(ClusterInstFullRestore, self).abort_task()
