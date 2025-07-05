/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file JobManager.h
 * @author h30009301
 * @brief 任务管理类
 * @version 0.1
 * @date 2022-04-17
 */

#ifndef _JOB_MANAGER_H_
#define _JOB_MANAGER_H_

class BaseJob {
public:
};

class JobManager {
public:
    bool AbortJob(std::string jobId)
    {
        return true;
    }
    std::map<std::string, BaseJob> m_jobMap;
};

#endif  // _JOB_MANAGER_H_