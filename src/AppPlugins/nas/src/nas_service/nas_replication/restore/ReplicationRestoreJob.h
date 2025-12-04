/*
* Copyright (c) Huawei Technologies Co., Ltd. 2021-2021. All rights reserved.
* Description: nas backup job
* Author: l00347293
* Create: 2021-12-25
*/

#ifndef DME_NAS_HOMO_RESTOREJOB_H
#define DME_NAS_HOMO_RESTOREJOB_H

#include "ReplicationCommonService.h"

class ReplicationRestoreJob : public ReplicationCommonService {
public:
    ReplicationRestoreJob();
    ~ReplicationRestoreJob() {};
    int PostJobInner() override;
    int CheckBackupJobType();
    int AllowBackupInLocalNode();
    bool UpdateBasicDeviceInfo(Module::ControlDeviceInfo &basicDeviceInfo) override;
    bool UpdateProductDeviceInfo(Module::ControlDeviceInfo &productDeviceInfo) override;
    bool InitDeviceInfo() override;
    bool InitializeTask() override;
    bool PreStartTask() override;
    bool CheckAndCreatePair() override;
    void CleanTask(AppProtect::JobResult::type status) override;
private:
    std::shared_ptr<AppProtect::RestoreJob> m_restorePara = nullptr;
    bool MonitorSnapshotRevert(int64_t &errorCode, time_t revertStartTime);
    bool GetJobInfoBody();
    void SetSecondaryResourceProtect(const std::vector<std::string> pairIdList, bool isActive);
    bool DeletePairWhenRestore(const RestoreLocation &restoreLocation);
    bool ConfirmRestoreLocation(RestoreLocation &restoreLocation);
    int callCheckCertThumbPrint(const AppProtect::ApplicationEnvironment& targetEnv);
    bool RevertSnapShotInStorage();
    bool SplitReplicationPairForRevertSnapshot();
};
#endif // DME_NAS_HOMO_RESTOREJOB_H
