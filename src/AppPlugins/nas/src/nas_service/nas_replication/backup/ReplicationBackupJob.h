/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
#ifndef DME_NAS_HOMO_BACKUPJOB_H
#define DME_NAS_HOMO_BACKUPJOB_H
#include "ReplicationCommonService.h"
#include "ReplicationDeviceManager.h"

class ReplicationBackupJob : public ReplicationCommonService {
public:
    ReplicationBackupJob();
    ~ReplicationBackupJob() {};
    int PostJobInner() override;
    int CheckBackupJobType();
    bool UpdateBasicDeviceInfo(Module::ControlDeviceInfo &basicDeviceInfo) override;
    bool UpdateProductDeviceInfo(Module::ControlDeviceInfo &productDeviceInfo) override;
    bool InitDeviceInfo() override;
    bool InitializeTask() override;
    bool PreStartTask() override;
    bool CheckAndCreatePair() override;
    void CleanTask(AppProtect::JobResult::type status) override;
    int AllowBackupInLocalNode();
    bool GetJobInfoBody();

private:
    std::shared_ptr<AppProtect::BackupJob> m_backupPara = nullptr;
    int AllowBackupInLocalNodeInner();
    void DeleteBackupSnapshot(AppProtect::JobResult::type status);
    bool GetRemoteFileSystemInfo();
    int callCheckCertThumbPrint(const AppProtect::ApplicationEnvironment& protectEnv);
    bool CreateSnapShotInStorage();
    bool ReportCopyAdditionalInfo();
    bool PrepareRemoteReplicatonPair();
    std::shared_ptr<AppProtect::StorageRepository> m_metaRepo = nullptr;
};

#endif // DME_NAS_HOMO_BACKUPJOB_H
