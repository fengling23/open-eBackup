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
#include "GetFusionStorageRequest.h"

namespace HcsPlugin {
    GetFusionStorageRequest::GetFusionStorageRequest() {}
    GetFusionStorageRequest::~GetFusionStorageRequest() {}

    Scope GetFusionStorageRequest::GetScopeType() const
    {
        return Scope::NONE;
    }

    ApiType GetFusionStorageRequest::GetApiType()
    {
        return ApiType::FUSION_STORAGE;
    }

    Scope GetFusionStorageRequest::GetTokenType() const
    {
        return m_tokenType;
    }

    bool GetFusionStorageRequest::TokenTypeIsSet() const
    {
        return m_tokenTypeIsSet;
    }

    std::string GetFusionStorageRequest::GetFusionStoragePort() const
    {
        return m_port;
    }

    void GetFusionStorageRequest::SetFusionStoragePort(const std::string &value)
    {
        m_port = value;
    }

    std::string GetFusionStorageRequest::GetFusionStorageUserName() const
    {
        return m_userName;
    }

    void GetFusionStorageRequest::SetFusionStorageUserName(const std::string &value)
    {
        m_userName = value;
    }

    std::string GetFusionStorageRequest::GetFusionStoragePassword() const
    {
        return m_password;
    }

    void GetFusionStorageRequest::SetFusionStoragePassword(const std::string &value)
    {
        m_password = value;
    }
}