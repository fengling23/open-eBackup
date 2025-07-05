/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetVolumeTypesResponse.cpp
 * @brief 获取卷类型信息
 * @version 0.1
 * @date 2023-8-21
 */
#include "GetVolumeTypesResponse.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetVolumeTypesResponse::GetVolumeTypesResponse() {}
GetVolumeTypesResponse::~GetVolumeTypesResponse() {}

bool GetVolumeTypesResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("GetVolumeTypeResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_volumeTypes)) {
        ERRLOG("Failed to trans data from json string to volume types.");
        return false;
    }
    return true;
}
VolumeTypeList GetVolumeTypesResponse::GetVolumeTypes() const
{
    return m_volumeTypes;
}

OPENSTACK_PLUGIN_NAMESPACE_END
