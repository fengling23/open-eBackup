/*
* Copyright (c) Huawei Technologies Co., Ltd. 2021-2021. All rights reserved.
* Description: backup job demo
* Author: z00581212
* Create: 2021-11-15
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
