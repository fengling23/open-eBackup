# /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GroupTypeRequest.cpp
 * @author
 * @brief 创建Group Type请求体定义
 * @version 0.1
 * @date 2023-2-8
 */
#include "GroupTypeRequest.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GroupTypeRequest::GroupTypeRequest() {}

GroupTypeRequest::~GroupTypeRequest() {}

Scope GroupTypeRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType GroupTypeRequest::GetApiType()
{
    return ApiType::CINDER;
}

GroupTypeRequestBodyMsg GroupTypeRequest::GetBody() const
{
    return m_body;
}

bool GroupTypeRequest::BodyIsSet() const
{
    return m_bodyIsSet;
}

void GroupTypeRequest::UnsetBody()
{
    m_bodyIsSet = false;
}

void GroupTypeRequest::SetBody(const GroupTypeRequestBodyMsg& body)
{
    m_body = body;
    m_bodyIsSet = true;
}

void GroupTypeRequest::SetGroupTypeId(const std::string &groupTypeId)
{
    m_groupTypeId = groupTypeId;
}
 
std::string GroupTypeRequest::GetGroupTypeId() const
{
    return m_groupTypeId;
}
 
std::string GroupTypeRequest::GetApiVersion() const
{
    return m_apiVersion;
}
 
void GroupTypeRequest::SetApiVersion(const std::string apiVersion)
{
    m_apiVersion = apiVersion;
}

OPENSTACK_PLUGIN_NAMESPACE_END
