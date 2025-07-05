/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file EngineFactory.h
 * @author t00302329
 * @brief 保护引擎工厂类
 * @version 0.1
 * @date 2022-04-15
 */

#ifndef ENGINE_FACTORY_H
#define ENGINE_FACTORY_H

#include <memory>
#include <job/JobCommonInfo.h>

#include <common/Macros.h>
#include <common/Structs.h>
#include <protect_engines/ProtectEngine.h>

namespace VirtPlugin {
using PipelinePtr = std::function<std::shared_ptr<ProtectEngine>(std::shared_ptr<JobHandle>, std::string, std::string)>;
using EngineFactoryPipeline = std::unordered_map<std::string, PipelinePtr>;

class EngineFactory {
public:
    /**
     *  @brief 根据生产环境类型构造对应的保护引擎
     *
     *  @param jobType [IN]任务类型，指示用于根据类型从实际的JobCommonInfo解析出所需的任务信息
     *  @param jobInfo [IN]任务信息
     *  @return ProtectEngine 对应类型的保护引擎
     */
    static std::shared_ptr<ProtectEngine> CreateProtectEngine(const JobType &jobType,
        std::shared_ptr<JobCommonInfo> jobInfo, std::string jobId, std::string subJobId);

    static std::shared_ptr<ProtectEngine> CreateProtectEngineWithoutTask(const std::string appType);

private:
#ifndef WIN32
    static std::shared_ptr<ProtectEngine> CreateK8SEngine(std::shared_ptr<JobHandle> jobHandle,
        std::string jobId, std::string subJobId);
    static std::shared_ptr<ProtectEngine> CreateHCSEngine(std::shared_ptr<JobHandle> jobHandle,
        std::string jobId, std::string subJobId);
    static std::shared_ptr<ProtectEngine> CreateOpenStackEngine(std::shared_ptr<JobHandle> jobHandle,
        std::string jobId, std::string subJobId);
    static std::shared_ptr<ProtectEngine> CreateApsaraStackEngine(std::shared_ptr<JobHandle> jobHandle,
        std::string jobId, std::string subJobId);
    static std::shared_ptr<ProtectEngine> CreateCNwareEngine(std::shared_ptr<JobHandle> jobHandle,
        std::string jobId, std::string subJobId);
    static std::shared_ptr<ProtectEngine> CreateNutanixEngine(std::shared_ptr<JobHandle> jobHandle,
        std::string jobId, std::string subJobId);
#else
    static std::shared_ptr<ProtectEngine> CreateHyperVEngine(std::shared_ptr<JobHandle> jobHandle,
        std::string jobId, std::string subJobId);
#endif
private:
    static EngineFactoryPipeline m_enginePipeline;
};
}

#endif  // _ENGINE_FACTORY_H_
