/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetVolumeTypesRequest.cpp
 * @brief 获取卷类型
 * @version 0.1
 * @date 2023-8-21
 */
#include "GetVolumeTypesRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetVolumeTypesRequest::GetVolumeTypesRequest() {}
GetVolumeTypesRequest::~GetVolumeTypesRequest() {}

Scope GetVolumeTypesRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType GetVolumeTypesRequest::GetApiType()
{
    return ApiType::CINDER;
}

void GetVolumeTypesRequest::SetVolumeTypeName(const std::string &volumeTypeName)
{
    m_VolumeTypeName = volumeTypeName;
}

std::string GetVolumeTypesRequest::GetVolumeTypeName() const
{
    return m_VolumeTypeName;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END