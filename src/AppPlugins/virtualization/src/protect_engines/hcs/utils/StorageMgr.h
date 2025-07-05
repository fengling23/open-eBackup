/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file StorageMgr.h
 * @author cwx1140101
 * @brief 存储接口管理
 * @version 0.1
 * @date 2022-06-28
 */
#ifndef HCS_STORAGE_MGR_H
#define HCS_STORAGE_MGR_H
#include <mutex>
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/hcs/common/HcsCommonInfo.h"
#include "protect_engines/hcs/common/HcsConstants.h"
#include "volume_handlers/oceanstor/ApiOperatorManager.h"

namespace HcsPlugin {
class StorageMgr {
public:
    static bool GetStorageSystemInfo(const ControlDeviceInfo &info, StorageSysInfo &storageSysInfo,
        std::string &errorStr, bool isOpService = false);
};
}

#endif