/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file class InstantRestoreJob.h
 * @author y30044448
 * @brief 即时恢复流程控制头文件
 * @version 0.1
 * @date 2024-03-05
 */
#ifndef INSTANT_RESTORE_JOB_H
#define INSTANT_RESTORE_JOB_H

#include <unordered_map>
#include <vector>
#include <list>
#include "../restore/RestoreJob.h"

namespace VirtPlugin {
class InstantRestoreJob : public RestoreJob {
public:
    InstantRestoreJob() {};
    ~InstantRestoreJob() {};
    EXTER_ATTACK virtual int PrerequisiteJob() override;
    EXTER_ATTACK virtual int GenerateSubJob() override;
    EXTER_ATTACK virtual int ExecuteSubJob() override;
    EXTER_ATTACK virtual int PostJob() override;

    bool InitHandlers() override;

private:
    int PreInstantJobInner();
    void PreInitInstantStateHandles();
    int CheckBeforeMount();
    void SetGenerateJobStateMachine();
    int GenerateSubJobPreHook();
    int GenerateJobInit();
    int CreateSubTasks();
    int PutSubTasksToFrame();
    int ExecuteSubJobInner();
    void SubJobStateInit();
    int SubTaskInitialize();
    int SubTaskExecute();
    int SubJobMigrateVolume();
    bool LoadMetaData() override;
    bool LoadLiveMetaData();
    int SaveVMInfo(const VMInfo &vmInfo);
    int PostJobInner();
    int PostJobStateInit();
    int DeleteLiveMachine();
    int PostClean();
    int PostJobPreHook();
    int PostJobPostHook();
    int SubJobPowerOnMachine();
    int PowerOnMachine();
    int SubJobRenameMachine();
    void WaitTimeForSystemReady();

private:
    VMInfo m_newVm;

    Livemount m_cacheInfo;
};
}
#endif