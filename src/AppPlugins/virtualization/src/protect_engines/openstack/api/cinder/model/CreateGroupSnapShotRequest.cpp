# /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateGroupSnapShotRequest.cpp
 * @author
 * @brief 创建Group Snapshot请求体实现
 * @version 0.1
 * @date 2022-10-25
 */
#include "CreateGroupSnapShotRequest.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

CreateGroupSnapShotRequest::CreateGroupSnapShotRequest() {}

CreateGroupSnapShotRequest::~CreateGroupSnapShotRequest() {}

Scope CreateGroupSnapShotRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType CreateGroupSnapShotRequest::GetApiType()
{
    return ApiType::CINDER;
}

GroupSnapShotRequestBodyMsg CreateGroupSnapShotRequest::GetBody() const
{
    return m_body;
}

bool CreateGroupSnapShotRequest::BodyIsSet() const
{
    return m_bodyIsSet;
}

void CreateGroupSnapShotRequest::UnsetBody()
{
    m_bodyIsSet = false;
}

void CreateGroupSnapShotRequest::SetBody(const GroupSnapShotRequestBodyMsg& body)
{
    m_body = body;
    m_bodyIsSet = true;
}

std::string CreateGroupSnapShotRequest::GetApiVersion() const
{
    return m_apiVersion;
}

void CreateGroupSnapShotRequest::SetApiVersion(const std::string apiVersion)
{
    m_apiVersion = apiVersion;
    m_apiVersionIsSet = true;
}

bool CreateGroupSnapShotRequest::ApiVersionIsSet() const
{
    return m_apiVersionIsSet;
}

OPENSTACK_PLUGIN_NAMESPACE_END
