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

from common.process_handle import process_handle
from demo.demodb.common.log import log
from demo.demodb.handle.resource.resource_ability import ResourceAbility
from demo.demodb.handle.backup.backup_ability import BackupAbility
from demo.demodb.handle.job.job_ability import JobAbility
#from common.process_handle import process_handle_demo

fun = {
    ## 资源接入    
    'CheckApplication': ResourceAbility.check_application,
    'QueryCluster': ResourceAbility.query_cluster,
    'ListApplicationResourceV2': ResourceAbility.list_application_v2,
    ## 备份
    'QueryBackupCopy': BackupAbility.query_backup_copy,
    'AllowBackupInLocalNode': BackupAbility.allow_backup_in_local_node,
    'AllowBackupSubJobInLocalNode': BackupAbility.allow_backup_sub_job_in_local_node,
    'CheckBackupJobType': BackupAbility.check_backup_job_type,
    'BackupPrerequisite': BackupAbility.backup_prerequisite,
    'BackupPrerequisiteProgress': BackupAbility.backup_prerequisite_progress,
    'BackupGenSubJob': BackupAbility.backup_gen_sub_job,
    'Backup': BackupAbility.backup,
    'BackupPostJob': BackupAbility.backup_post_job,
    'BackupPostJobProgress': BackupAbility.backup_post_job_progress,

    'QueryJobPermission': JobAbility.query_job_permission,
}

if __name__ == '__main__':
    log.info("Enter DEMO Plugin process")
    print("Start DEMO Plugin")
    print(f'sys.argv is {sys.argv}, sys.stdin is {sys.stdin}, fun is {fun}')
    #process_handle_demo(log, sys.argv, sys.stdin, fun)
    process_handle(log, sys.argv, sys.stdin, fun)
    log.info("TEST DEMO process finished")
