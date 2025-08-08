/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
#ifndef OBS_PLUGIN_ERROR_CODE_H
#define OBS_PLUGIN_ERROR_CODE_H

// *********************框架内部错误码************************
static const int NO_AGNET_AVAILABLE = 256; // 对象不存在

static const uint32_t E_RESOURCE_DIR_NOT_EXIST = 0x5E02503F;
static const uint32_t E_RESOURCE_NO_ACCESS_RIGHT = 0x5E025040;
static const uint32_t E_RESOURCE_TYPE_INVALID = 0x5E025042;

static const uint32_t E_QUERIED_RESOURCE_NOT_EXIST = 1677929217; // 查询对象不存在

namespace ObsErrorCode {
    constexpr int64_t BACKUP_PARAMETER_CHECK_FAILED_ERROR_CODE = 1577209947; // 备份参数检查错误时的错误码
    constexpr int64_t ERROR_AGENT_INTERNAL_ERROR = 1577209867;
    constexpr int64_t ERROR_OBS_SCAN_PROTECTED_SERVER_NOT_REACHABLE = 1577209924;
    constexpr int64_t ERROR_OBS_SCAN_SECONDARY_SERVER_NOT_REACHABLE = 1577209925;
    constexpr int64_t ERROR_BACKUP_FAILED_NOACCESS_ERROR = 1577213548;
    constexpr int64_t ERROR_BACKUP_FAILED_NOSPACE_ERROR = 1577209929;
    constexpr int64_t ERROR_OBS_BACKUP_PROTECTED_SERVER_NOT_REACHABLE = 1577209930;
    constexpr int64_t ERROR_OBS_BACKUP_SECONDARY_SERVER_NOT_REACHABLE = 1577209931;
}

#endif // OBS_PLUGIN_ERROR_CODE_H
