/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file ResourceListDetail.h
 * @author yangxinrui
 * @brief cnware常用常量
 * @version 0.1
 * @date 2023-11-23
 */
#ifndef CNWARE_CONSTANTS_H
#define CNWARE_CONSTANTS_H

#include <vector>
#include <string>
#include "protect_engines/cnware/common/StorageStruct.h"

namespace CNwarePlugin {

enum PoolType {
    None,
    FCSAN,
    IPSAN,
    NAS,
    Distribute,
    Local,
    NVMe
};

enum PoolStatus {
    CREATING = 1,
    USED,
    UNUSED
};

enum NameType {
    UnSet = 0,
    PoolName,
    Resource,
    Device
};

enum DriverType {
    QOCW2 = 1,  // 智能
    RAW         // 高速
};

const std::map<std::string, CNwareType> typeMap = {
{"CNwareHostPool", CNwareType::Pool},
{"CNwareHost",     CNwareType::Host},
{"CNwareCluster",  CNwareType::Cluster},
{"CNwareVm",       CNwareType::VM},
{"CNwareDisk",     CNwareType::Disk},
{"CNware",     CNwareType::All}
};
const std::string CNWARE_VERSION_V1 = "8.2";
const std::string PREALLOCATION_OFF = "off";  // 精简置备类型
const std::string CNWARE_LIVEMOUNT_PREFIX = "LiveMounting-";
const int CNWARE_ATTACH_LIMIT_V1 = 16; // CNware 8.2 版本
const int CNWARE_ATTACH_LIMIT_V2 = 60;
}
#endif // CNWARE_CONSTANTS_H