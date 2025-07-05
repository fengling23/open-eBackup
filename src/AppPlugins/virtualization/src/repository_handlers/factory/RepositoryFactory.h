/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file RepositoryFactory.h
 * @author h00606494
 * @brief 存储仓工厂
 * @version 0.1
 * @date 2022-05-28
 */

#ifndef REPOSITORY_FACTORY_HANDLER_H
#define REPOSITORY_FACTORY_HANDLER_H

#include <memory>
#include <common/Macros.h>
#include <common/Structs.h>
#include <repository_handlers/RepositoryHandler.h>

namespace VirtPlugin {
class RepositoryFactory {
public:
    /**
     *  @brief 根据仓类型构造对应的仓实例
     *
     *  @param storageRepo [IN] 仓信息
     *  @return RepositoryHandler 对应类型的仓实例
     */
    static std::shared_ptr<RepositoryHandler> CreateRepositoryHandler(
        const AppProtect::StorageRepository &storageRepo);
};
}

#endif