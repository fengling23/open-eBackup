/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file RepositoryFactory.cpp
 * @author h00606494
 * @brief 存储仓工厂
 * @version 0.1
 * @date 2022-05-28
 */

#include "RepositoryFactory.h"
#include <repository_handlers/filesystem/FileSystemHandler.h>
#ifdef WIN32
#include <repository_handlers/win32filesystem/Win32FileSystemHandler.h>
#endif

namespace VirtPlugin {
std::shared_ptr<RepositoryHandler> RepositoryFactory::CreateRepositoryHandler(
    const AppProtect::StorageRepository &storageRepo)
{
#ifdef WIN32
    return std::make_shared<Win32FileSystemHandler>();
#else
    switch (storageRepo.protocol) {
        case RepositoryProtocolType::CIFS:
        case RepositoryProtocolType::NFS:
            return std::make_shared<FileSystemHandler>();
        default:
            return nullptr;
    }
#endif
}
}