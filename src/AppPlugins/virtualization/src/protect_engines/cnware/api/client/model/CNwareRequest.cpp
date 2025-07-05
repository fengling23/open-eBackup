/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file CNwareProtectEngine.h
 * @author y30044448
 * @brief CNware请求类
 * @version 0.1
 * @date 2023-11-23
 */

#include "CNwareRequest.h"

namespace CNwarePlugin {

Scope CNwareRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType CNwareRequest::GetApiType()
{
    return ApiType::CNWARE;
}

std::string CNwareRequest::GetBody()
{
    return m_body;
}

void CNwareRequest::SetIpPort(std::string port)
{
    m_port = port;
    return;
}

std::string CNwareRequest::GetPort()
{
    return m_port;
}

bool CNwareRequest::BuildBody(const std::string &body)
{
    if (body.empty()) {
        m_body = "{}";
    } else {
        m_body = body;
    }
    return true;
}

void CNwareRequest::SetResourceId(const std::string &id)
{
    m_id = id;
    return;
}

std::string CNwareRequest::GetResourceId()
{
    return m_id;
}
}