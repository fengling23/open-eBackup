/*
* Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
* Description: livemount job manager
* Author: z30020916
* Create: 2023-03-01
*/

#include "LivemountJobManager.h"
#include "define/Types.h"
#include "log/Log.h"

using namespace std;

LivemountJobManager::LivemountJobManager()
{}

LivemountJobManager::~LivemountJobManager()
{}

LivemountJobManager& LivemountJobManager::GetInstance()
{
    static LivemountJobManager inst;
    return inst;
}

int LivemountJobManager::RegisterJob(const std::string& jobId, LivemountJobStatus status)
{
    INFOLOG("Enter RegisterJob %s, %d", jobId.c_str(), static_cast<int>(status));
    lock_guard<std::mutex> lk(m_mtx);
    if (m_jobStatusMap.count(jobId) > 0) {
        WARNLOG("Exist job id %s", jobId.c_str());
        return Module::FAILED;
    }
    m_jobStatusMap.emplace(jobId, status);
    return Module::SUCCESS;
}

int LivemountJobManager::UpdateJobStatus(const std::string& jobId, LivemountJobStatus status)
{
    lock_guard<std::mutex> lk(m_mtx);
    if (m_jobStatusMap.count(jobId) == 0) {
        ERRLOG("not found job id : %s", jobId.c_str());
        return Module::FAILED;
    }
    m_jobStatusMap[jobId] = status;
    return Module::SUCCESS;
}

LivemountJobStatus LivemountJobManager::GetJobStatus(const std::string& jobId)
{
    lock_guard<std::mutex> lk(m_mtx);
    if (m_jobStatusMap.count(jobId) == 0) {
        ERRLOG("not found job id : %s", jobId.c_str());
        return LivemountJobStatus::INVALID;
    }
    return m_jobStatusMap[jobId];
}

void LivemountJobManager::RemoveJob(const std::string& jobId)
{
    lock_guard<std::mutex> lk(m_mtx);
    if (m_jobStatusMap.count(jobId) == 0) {
        ERRLOG("not found job id : %s", jobId.c_str());
        return;
    }
    m_jobStatusMap.erase(jobId);
}