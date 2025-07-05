# /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file VolumeGroupRequest.cpp
 * @author
 * @brief 创建Volume Group请求体定义
 * @version 0.1
 * @date 2022-10-25
 */
#include "VolumeGroupRequest.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

VolumeGroupRequest::VolumeGroupRequest() {}

VolumeGroupRequest::~VolumeGroupRequest() {}

Scope VolumeGroupRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType VolumeGroupRequest::GetApiType()
{
    return ApiType::CINDER;
}

VolumeGroupRequestBodyMsg VolumeGroupRequest::GetBody() const
{
    return m_body;
}

bool VolumeGroupRequest::BodyIsSet() const
{
    return m_bodyIsSet;
}

void VolumeGroupRequest::UnsetBody()
{
    m_bodyIsSet = false;
}

void VolumeGroupRequest::SetBody(const VolumeGroupRequestBodyMsg& body)
{
    m_body = body;
    m_bodyIsSet = true;
}

void VolumeGroupRequest::SetApiVersion(const std::string apiVersion)
{
    m_apiVersion = apiVersion;
}

std::string VolumeGroupRequest::GetApiVersion() const
{
    return m_apiVersion;
}

bool VolumeGroupRequest::ApiVersionIsSet() const
{
    return  m_apiVersionIsSet;
}

void VolumeGroupRequest::SetGroupId(const std::string groupId)
{
    m_groupId = groupId;
}
 
std::string VolumeGroupRequest::GetGroupId() const
{
    return m_groupId;
}

OPENSTACK_PLUGIN_NAMESPACE_END
