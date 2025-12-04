/*
* Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
* Description: livemount job manager
* Author: z30020916
* Create: 2023-03-01
*/
#ifndef LIVEMOUNT_JOB_MANAGER_H
#define LIVEMOUNT_JOB_MANAGER_H

#include <unordered_map>
#include <mutex>
#include <string>

enum class LivemountJobStatus {
    INIT,
    PENDING,
    SUCCESS,
    FAILED,
    INVALID
};

class LivemountJobManager {
public:
    static LivemountJobManager& GetInstance();
    int RegisterJob(const std::string& jobId, LivemountJobStatus status = LivemountJobStatus::INIT);
    int UpdateJobStatus(const std::string& jobId, LivemountJobStatus status);
    LivemountJobStatus GetJobStatus(const std::string& jobId);
    void RemoveJob(const std::string& jobId);

private:
    LivemountJobManager();
    ~LivemountJobManager();

    std::mutex m_mtx;
    std::unordered_map<std::string, LivemountJobStatus> m_jobStatusMap;
};

#endif