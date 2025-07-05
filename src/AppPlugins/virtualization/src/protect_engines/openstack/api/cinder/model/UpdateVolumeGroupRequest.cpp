# /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file UpdateVolumeGroupRequest.cpp
 * @author
 * @brief 添加卷到Volume Group请求体实现
 * @version 0.1
 * @date 2022-10-25
 */
#include "UpdateVolumeGroupRequest.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

UpdateVolumeGroupRequest::UpdateVolumeGroupRequest() {}

UpdateVolumeGroupRequest::~UpdateVolumeGroupRequest() {}

Scope UpdateVolumeGroupRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType UpdateVolumeGroupRequest::GetApiType()
{
    return ApiType::CINDER;
}

UpdateGroupRequestBodyMsg UpdateVolumeGroupRequest::GetBody() const
{
    return m_body;
}

bool UpdateVolumeGroupRequest::BodyIsSet() const
{
    return m_bodyIsSet;
}

void UpdateVolumeGroupRequest::UnsetBody()
{
    m_bodyIsSet = false;
}

void UpdateVolumeGroupRequest::SetBody(const UpdateGroupRequestBodyMsg& body)
{
    m_body = body;
    m_bodyIsSet = true;
}

void UpdateVolumeGroupRequest::SetGroupId(const std::string groupId)
{
    m_groupId = groupId;
}

std::string UpdateVolumeGroupRequest::GetGroupId() const
{
    return m_groupId;
}

std::string UpdateVolumeGroupRequest::GetApiVersion() const
{
    return m_apiVersion;
}

void UpdateVolumeGroupRequest::SetApiVersion(const std::string apiVersion)
{
    m_apiVersion = apiVersion;
    m_apiVersionIsSet = true;
}

bool UpdateVolumeGroupRequest::ApiVersionIsSet() const
{
    return m_apiVersionIsSet;
}

OPENSTACK_PLUGIN_NAMESPACE_END
