/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file FusionStorageApiFactory.h
 * @author WX1252978
 * @brief 对接分布式存储接口工厂类
 * @version 0.1
 * @date 2023-05-23
 */

#ifndef FUSION_STORAGE_API_FACTORY_H
#define FUSION_STORAGE_API_FACTORY_H

#include <string>
#include <memory>
#include <common/Structs.h>
#include "FusionStorageRestApiOperator.h"

namespace VirtPlugin {
class FusionStorageApiFactory {
public:
    FusionStorageApiFactory(const FusionStorageApiFactory &) = delete;
    FusionStorageApiFactory &operator=(const FusionStorageApiFactory &) = delete;

    static FusionStorageApiFactory *GetInstance();

    std::shared_ptr<FusionStorageApi> CreateFusionStorageApi(
        const std::string &apiMode, const std::string &fusionStorMgrIp, const std::string &poolID);

    ~FusionStorageApiFactory();

private:
    FusionStorageApiFactory();

private:
    std::string m_apiMode;
};
}  // namespace VirtPlugin

#endif  // _FUSION_STORAGE_API_FACTORY_H_