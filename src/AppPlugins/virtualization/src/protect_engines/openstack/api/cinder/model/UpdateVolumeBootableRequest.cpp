/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file UpdateVolumeBootableRequest.cpp
 * @author
 * @brief 更改卷可启动字段请求体定义
 * @version 0.1
 * @date 2023-8-22
 */
#include "UpdateVolumeBootableRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
UpdateVolumeBootableRequest::UpdateVolumeBootableRequest() : m_volumeId(""), m_volumeIdIsSet(false)
{}

UpdateVolumeBootableRequest::~UpdateVolumeBootableRequest() {}

Scope UpdateVolumeBootableRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType UpdateVolumeBootableRequest::GetApiType()
{
    return ApiType::CINDER;
}

std::string UpdateVolumeBootableRequest::GetVolumeId() const
{
    return m_volumeId;
}

void UpdateVolumeBootableRequest::SetVolumeId(const std::string& value)
{
    m_volumeId = value;
    m_volumeIdIsSet = true;
}

bool UpdateVolumeBootableRequest::VolumeIdIsSet() const
{
    return m_volumeIdIsSet;
}

void UpdateVolumeBootableRequest::UnsetVolumeId()
{
    m_volumeIdIsSet = false;
}

OPENSTACK_PLUGIN_NAMESPACE_END