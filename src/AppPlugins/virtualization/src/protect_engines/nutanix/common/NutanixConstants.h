/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2024. All rights reserved.
 *
 * @file NutanixConstants.h
 * @author q30046231
 * @brief Nutanix常用常量
 * @version 0.1
 * @date 2024-10-17
 */
#ifndef NUTANIX_CONSTANTS_H
#define NUTANIX_CONSTANTS_H

#include <vector>
#include <string>

namespace NutanixPlugin {

enum class PoolType {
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

enum class NutanixType {
    Pool,
    Cluster,
    Host,
    VM,
    Disk,
    All
};

const std::map<std::string, NutanixType> typeMap = {
    {"NutanixHostPool", NutanixType::Pool},
    {"NutanixHost",     NutanixType::Host},
    {"NutanixCluster",  NutanixType::Cluster},
    {"NutanixVm",       NutanixType::VM},
    {"NutanixDisk",     NutanixType::Disk},
    {"Nutanix",     NutanixType::All}
};

const int NUTANIX_ATTACH_LIMIT = 256;
const std::string BUS_TYPE_STR_SCSI = "scsi";
const std::string DEFAULT_AFFINITY_POLICY = "AFFINITY"; // 默认主机亲和策略
}
#endif // NUTANIX_CONSTANTS_H