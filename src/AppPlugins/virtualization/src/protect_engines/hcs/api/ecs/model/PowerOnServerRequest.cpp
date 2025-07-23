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
#include "PowerOnServerRequest.h"

namespace HcsPlugin {
PowerOnServerRequest::PowerOnServerRequest() : m_serverId(""), m_serverIdIsSet(false)
{}

PowerOnServerRequest::~PowerOnServerRequest() = default;

Scope PowerOnServerRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType PowerOnServerRequest::GetApiType()
{
    return ApiType::ECS;
}

std::string PowerOnServerRequest::GetServerId() const
{
    return m_serverId;
}

void PowerOnServerRequest::SetServerId(const std::string &value)
{
    m_serverId = value;
    m_serverIdIsSet = true;
}

bool PowerOnServerRequest::ServerIdIsSet() const
{
    return m_serverIdIsSet;
}

void PowerOnServerRequest::UnsetServerId()
{
    m_serverIdIsSet = false;
}
}