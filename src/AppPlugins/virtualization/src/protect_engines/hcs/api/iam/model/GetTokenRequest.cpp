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
#include "GetTokenRequest.h"

namespace HcsPlugin {
GetTokenRequest::GetTokenRequest() {}

GetTokenRequest::~GetTokenRequest() {}

Scope GetTokenRequest::GetScopeType() const
{
    return Scope::USER_DOMAIN;
}

ApiType GetTokenRequest::GetApiType()
{
    return ApiType::IAM;
}

Scope GetTokenRequest::GetTokenType() const
{
    return m_tokenType;
}

bool GetTokenRequest::TokenTypeIsSet() const
{
    return m_tokenTypeIsSet;
}

void GetTokenRequest::SetTokenType(const Scope &value)
{
    m_tokenType = value;
    m_tokenTypeIsSet = true;
}
}