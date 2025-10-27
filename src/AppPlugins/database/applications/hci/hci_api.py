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
import signal

from common.process_handle import process_handle
from hci.logger import log
from hci.services.resource_api import ResourceAPI
from hci.services.backup_api import BackupApi
from hci.services.restore_api import RestoreApi
from hci.services.livemount_api import LivemountApi

'''
功能映射字典
'''
fun = {
    'CheckApplication': ResourceAPI.check_application,
    'ListApplicationResourceV2': ResourceAPI.list_application_resource,
    'QueryCluster': ResourceAPI.query_cluster,
    'AllowBackupInLocalNode': BackupApi.allow_backup_in_local_node,
    'AllowBackupSubJobInLocalNode': BackupApi.allow_backup_in_local_node,
    'CheckBackupJobType': BackupApi.check_backup_job_type,
    'QueryJobPermission': BackupApi.query_job_permission,
    'BackupPrerequisite': BackupApi.backup_prerequisite,
    'BackupPrerequisiteProgress': BackupApi.backup_prerequisite_progress,
    'BackupGenSubJob': BackupApi.backup_gen_sub_job,
    'Backup': BackupApi.backup,
    "BackupProgress": BackupApi.query_backup_progress,
    "BackupPostJob": BackupApi.backup_post_job,
    'BackupPostJobProgress': BackupApi.backup_post_job_progress,
    "QueryBackupCopy": BackupApi.query_backup_copy,
    "AbortJob": BackupApi.abort_job,
    'AllowRestoreInLocalNode': RestoreApi.allow_restore_in_local_node,
    'AllowRestoreSubJobInLocalNode': RestoreApi.allow_restore_in_local_node,
    'RestorePrerequisite': RestoreApi.restore_prerequisite,
    'RestorePrerequisiteProgress': RestoreApi.restore_prerequisite_progress,
    'RestoreGenSubJob': RestoreApi.restore_gen_sub_job,
    'Restore': RestoreApi.restore,
    'RestoreProgress': RestoreApi.query_restore_progress,
    'RestorePostJob': RestoreApi.restore_post_job,
    'RestorePostJobProgress': RestoreApi.restore_post_job_progress,
    'LiveMount':LivemountApi.livemount,
    'LivemountProgress':LivemountApi.query_livemount_progress,
    'CancelLiveMount':LivemountApi.cancle_livemount,
    'CancleLivemountProgress':LivemountApi.query_livemount_progress
}

# hci Plugin API 入口
if __name__ == '__main__':
    """
    功能描述:执行K8S插件主程序
    参数:
    @1: 请求类型
    @2: 请求的ID
    @3: 主任务ID
    @4: 子任务ID
    输入:
    标准输入数据为外部程序通过管道向插件程序注入的各项参数数据（可能携带敏感数据）
    样例:
    python3 hci_api.py Backup 1657539915784 2e0c6c0b faa3e2c0
    """
    # 打印日志
    log.info('Enter hci Plugin process')
    signal.signal(signal.SIGINT, BackupApi.handle_signal)
    signal.signal(signal.SIGTERM, BackupApi.handle_signal)
    process_handle(log, sys.argv, sys.stdin, fun)
    log.info('Exit  hci Plugin process')
