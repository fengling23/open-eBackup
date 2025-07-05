/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateServerRequest.h
 * @author l30048621
 * @brief 创建虚拟机
 * @version 0.1
 * @date 2023-8-22
 */
#include "CreateServerRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

CreateServerRequest::CreateServerRequest() {}
CreateServerRequest::~CreateServerRequest() {}

Scope CreateServerRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType CreateServerRequest::GetApiType()
{
    return ApiType::NOVA;
}

std::string CreateServerRequest::GetBody() const
{
    return m_body;
}

bool CreateServerRequest::BodyIsSet() const
{
    return m_bodyIsSet;
}

void CreateServerRequest::UnsetBody()
{
    m_bodyIsSet = false;
}

void CreateServerRequest::SetBody(const std::string& body)
{
    m_body = body;
    m_bodyIsSet = true;
}

OPENSTACK_PLUGIN_NAMESPACE_END
