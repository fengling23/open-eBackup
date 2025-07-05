/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file HcsConstants.h
 * @author jwx941406
 * @brief HCS全局参数
 * @version 0.1
 * @date 2022-06-28
 */
#ifndef HCS_CONSTANTS_H
#define HCS_CONSTANTS_H

#include "HcsMacros.h"

HCS_PLUGIN_NAMESPACE_BEGIN
const std::string SERVER_STATUS_ACTIVE = "ACTIVE";
const std::string SERVER_STATUS_SHUTOFF = "SHUTOFF";
const std::string VOLUME_STATUS_AVAILABLE = "available";
const std::string VOLUME_STATUS_INUSE = "in-use";
const int PART_MISS = 1; // VDC管理员部分删除情况
HCS_PLUGIN_NAMESPACE_END

#endif