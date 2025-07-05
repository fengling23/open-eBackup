/**
* Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
*
* @file CNwareProtectEngine.h
* @author c00401003
* @brief CNware请求类
* @version 0.1
* @date 2024-10-23
*/

#include "NutanixRequest.h"

namespace NutanixPlugin {

Scope NutanixRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType NutanixRequest::GetApiType()
{
    return ApiType::NUTANIX;
}

std::string NutanixRequest::GetBody()
{
    return m_body;
}

void NutanixRequest::SetIpPort(std::string port)
{
    m_port = port;
    return;
}

std::string NutanixRequest::GetPort() const
{
    return m_port;
}

bool NutanixRequest::BuildBody(std::string &body)
{
    m_body = body;
    return true;
}

void NutanixRequest::SetResourceId(const std::string &id)
{
    m_id = id;
    return;
}

std::string NutanixRequest::GetResourceId()
{
    return m_id;
}
}