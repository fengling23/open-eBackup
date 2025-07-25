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
#include "GetServerListResponse.h"
#include <common/JsonHelper.h>
#include "log/Log.h"

namespace {
const std::string MODULE_NAME = "GetServerListResponse";
}

HCS_PLUGIN_NAMESPACE_BEGIN

GetServerListResponse::GetServerListResponse() {}

GetServerListResponse::~GetServerListResponse() {}

bool GetServerListResponse::Serial()
{
    if (m_body.empty()) {
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_serverListDetail)) {
        ERRLOG("Failed to trans data from json string to struct.");
        return false;
    }
    return true;
}

ProjectServerDetailList GetServerListResponse::GetServerListDetail() const
{
    return m_serverListDetail;
}


HCS_PLUGIN_NAMESPACE_END