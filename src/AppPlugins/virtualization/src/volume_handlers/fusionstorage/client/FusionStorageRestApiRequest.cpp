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
#include "FusionStorageRestApiRequest.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

FusionStorageRestApiRequest::FusionStorageRestApiRequest()
{}

FusionStorageRestApiRequest::~FusionStorageRestApiRequest()
{}

Scope FusionStorageRestApiRequest::GetScopeType() const
{
    return Scope::NONE;
}

ApiType FusionStorageRestApiRequest::GetApiType()
{
    return ApiType::FUSIONSTORAGE;
}

Scope FusionStorageRestApiRequest::GetTokenType() const
{
    return m_tokenType;
}

std::string FusionStorageRestApiRequest::GetToken() const
{
    return m_token;
}

void FusionStorageRestApiRequest::SetToken(const std::string &value)
{
    m_token = value;
}

std::string FusionStorageRestApiRequest::GetMgrPort() const
{
    return m_mgrPort;
}

void FusionStorageRestApiRequest::SetMgrPort(const std::string &value)
{
    m_mgrPort = value;
}

VIRT_PLUGIN_NAMESPACE_END  // namespace VirtPlugin