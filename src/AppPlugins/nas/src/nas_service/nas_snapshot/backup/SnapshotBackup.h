/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* Description: snapshot backup
* Author: z00581212
* Create: 2022-04-25
*/

#ifndef NAS_SNAPSHOT_BACKUP_JOB_H
#define NAS_SNAPSHOT_BACKUP_JOB_H

#include "SnapshotCommon.h"

class SnapshotBackup : public SnapshotCommon {
public:
    SnapshotBackup() {}
    ~SnapshotBackup();
    int PrerequisiteJob() override;
    int GenerateSubJob() override;
    int ExecuteSubJob() override;
    int PostJob() override;

private:
    int PrerequisiteJobInner();
    int GenerateSubJobInner();
    int ExecuteSubJobInner();
    int PostJobInner();
    // common
    int InitJobInfo();
    // exec
    int CreateSnapshot();
    int CreateSnapshotOnDorado(const std::string& snapshotName);
    int CreateSnapshotOnFusionStorage(const std::string& snapshotName);
    int ReportCopyInfo();
    // post
    int DeleteBackupSnapshot();

private:
    std::shared_ptr<AppProtect::BackupJob> m_jobInfoPtr {nullptr};
};

#endif