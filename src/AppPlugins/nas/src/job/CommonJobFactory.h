/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CommonJobFactory.h
 * @brief Common job factory
 * @version 1.2.1
 * @date 2022-07-29
 * @author l00347293
 */

#ifndef COMMON_JOB_FACTORY_H
#define COMMON_JOB_FACTORY_H

#include <functional>
#include <map>
#include "JobFactoryBase.h"

// 此处是举例：#include "general/CommonBackupJob.h"
class CommonJobFactory : public JobFactoryBase {
public:
    CommonJobFactory(const CommonJobFactory&) = delete;
    CommonJobFactory& operator=(const CommonJobFactory&) = delete;
    static CommonJobFactory* GetInstance()
    {
        static CommonJobFactory instance;
        return &instance;
    }

    std::shared_ptr<BasicJob> CreateJob(
        const std::shared_ptr<JobCommonInfo>& jobInfo, JobType jobType) override;

private:
    CommonJobFactory();
    ~CommonJobFactory();

    uint64_t GetAppType(const std::shared_ptr<JobCommonInfo>& jobInfo, JobType jobType);
    uint64_t GetBackupAppType(const std::shared_ptr<JobCommonInfo>& jobInfo);
    uint64_t GetRestoreAppType(const std::shared_ptr<JobCommonInfo>& jobInfo);
    uint64_t GetDelCopyAppType(const std::shared_ptr<JobCommonInfo>& jobInfo);
    uint64_t GetLivemountAppType(const std::shared_ptr<JobCommonInfo>& jobCommonInfo);
    uint64_t GetIndexAppType(const std::shared_ptr<JobCommonInfo>& jobCommonInfo);
    uint64_t GetJobType(uint64_t appType, JobType jobType);
    template<typename T>
    std::shared_ptr<BasicJob> CreateFactoryJob(std::shared_ptr<JobCommonInfo> jobInfo);

    using JobFunc = std::function<std::shared_ptr<BasicJob>(std::shared_ptr<JobCommonInfo>, const uint64_t&)>;
    std::map<uint64_t, JobFunc> m_commonJobMap {};
};

#endif // COMMON_JOB_FACTORY_H