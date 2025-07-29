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
#include "PowerOffServerRequest.h"

namespace HcsPlugin {
PowerOffServerRequest::PowerOffServerRequest() : m_serverId(""), m_serverIdIsSet(false)
{}

PowerOffServerRequest::~PowerOffServerRequest() = default;

Scope PowerOffServerRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType PowerOffServerRequest::GetApiType()
{
    return ApiType::ECS;
}

std::string PowerOffServerRequest::GetServerId() const
{
    return m_serverId;
}

void PowerOffServerRequest::SetServerId(const std::string &value)
{
    m_serverId = value;
    m_serverIdIsSet = true;
}

bool PowerOffServerRequest::ServerIdIsSet() const
{
    return m_serverIdIsSet;
}

void PowerOffServerRequest::UnsetServerId()
{
    m_serverIdIsSet = false;
}
}