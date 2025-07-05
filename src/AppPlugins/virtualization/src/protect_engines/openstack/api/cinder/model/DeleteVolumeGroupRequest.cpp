/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file DeleteVolumeGroupRequest.cpp
 * @author
 * @brief 删除Volume Group请求体定义
 * @version 0.1
 * @date 2023-02-23
 */
#include "DeleteVolumeGroupRequest.h"
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
DeleteVolumeGroupRequest::DeleteVolumeGroupRequest() {}
 
DeleteVolumeGroupRequest::~DeleteVolumeGroupRequest() {}
 
Scope DeleteVolumeGroupRequest::GetScopeType() const
{
    return Scope::PROJECT;
}
 
ApiType DeleteVolumeGroupRequest::GetApiType()
{
    return ApiType::CINDER;
}
 
DeleteVolumeGroupRequestBodyMsg DeleteVolumeGroupRequest::GetBody() const
{
    return m_body;
}
 
void DeleteVolumeGroupRequest::SetBody(const DeleteVolumeGroupRequestBodyMsg& body)
{
    m_body = body;
}
 
void DeleteVolumeGroupRequest::SetApiVersion(const std::string apiVersion)
{
    m_apiVersion = apiVersion;
}
 
std::string DeleteVolumeGroupRequest::GetApiVersion() const
{
    return m_apiVersion;
}
 
void DeleteVolumeGroupRequest::SetGroupId(const std::string& groupId)
{
    m_groupId = groupId;
}
 
std::string DeleteVolumeGroupRequest::GetGroupId()
{
    return m_groupId;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END