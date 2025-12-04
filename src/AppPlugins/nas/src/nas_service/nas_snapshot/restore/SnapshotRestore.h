/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* Description: snapshot restore
* Author: z00581212
* Create: 2022-04-25
*/

#ifndef NAS_SNAPSHOT_RESTORE_JOB_H
#define NAS_SNAPSHOT_RESTORE_JOB_H

#include "SnapshotCommon.h"

class SnapshotRestore : public SnapshotCommon {
public:
    SnapshotRestore() {}
    ~SnapshotRestore();
    EXTER_ATTACK int PrerequisiteJob() override;
    EXTER_ATTACK int GenerateSubJob() override;
    EXTER_ATTACK int ExecuteSubJob() override;
    EXTER_ATTACK int PostJob() override;

private:
    int WaitingSnapshotRestoreComplete();
    int ExecuteSnapshotRestore(std::string& dtreeInfo);
    int PrerequisiteJobInner();
    int GenerateSubJobInner();
    int QuerySnapshotRollBackStatus(const int& maxRetryTime, std::string& rollbackStatus, std::string& endTime);
    int ExecuteSubJobInner();
    int PostJobInner() const;
    int InitJobInfo();
    int CheckExistSnapshot();

private:
    std::shared_ptr<AppProtect::RestoreJob> m_jobInfoPtr {nullptr};
    std::string m_snapshotName;
    std::string m_snapshotId;
    time_t m_revertStartTime;
};

#endif