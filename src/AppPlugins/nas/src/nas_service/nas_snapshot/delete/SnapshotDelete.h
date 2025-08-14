/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* Description: snapshot Delete
* Author: l30015744
* Create: 2022-06-06
*/
#ifndef NAS_SNAPSHOT_DELETE_JOB_H
#define NAS_SNAPSHOT_DELETE_JOB_H

#include "SnapshotCommon.h"

class SnapshotDelete : public SnapshotCommon {
public:
    SnapshotDelete() {}
    ~SnapshotDelete();
    int PrerequisiteJob() override;
    int GenerateSubJob() override;
    int ExecuteSubJob() override;
    int PostJob() override;

private:
    int GenerateSubJobInner();
    int ExecuteSubJobInner();
    int InitJobInfo();
    int ExecuteSnapshotDelete();

private:
    std::shared_ptr<AppProtect::DelCopyJob> m_jobInfoPtr {nullptr};
    std::string m_snapshotName;
    std::string m_snapshotId;
};

#endif