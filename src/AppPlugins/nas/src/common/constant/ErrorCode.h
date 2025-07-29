/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ErrorCode.h
 * @brief  Contains function declarations ErrorCode Operations
 * @version 1.0.0
 * @date 2022-03-21
 * @author zhushuai 30020916
 */

#ifndef NAS_PLUGIN_ERROR_CODE_H
#define NAS_PLUGIN_ERROR_CODE_H

#include "PluginNasTypes.h"

// *********************框架内部错误码************************
static const int NO_AGNET_AVAILABLE = 256; // 对象不存在

static const uint32_t E_RESOURCE_DIR_NOT_EXIST = 0x5E02503F;
static const uint32_t E_RESOURCE_NO_ACCESS_RIGHT = 0x5E025040;
static const uint32_t E_RESOURCE_TYPE_INVALID = 0x5E025042;

static const uint32_t E_QUERIED_RESOURCE_NOT_EXIST = 1677929217; // 查询对象不存在
#endif