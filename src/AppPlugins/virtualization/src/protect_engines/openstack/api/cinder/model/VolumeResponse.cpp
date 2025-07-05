/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file VolumeResponse.cpp
 * @author h00668904
 * @brief 创建新卷
 * @version 0.1
 * @date 2022-12-19
 */
#include "VolumeResponse.h"
OPENSTACK_PLUGIN_NAMESPACE_BEGIN

VolumeResponse::VolumeResponse() {}
VolumeResponse::~VolumeResponse() {}

bool VolumeResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("CreateVolumeResponse body is empty.");
        return false;
    }
    VolumeResponseBody vBody;
    if (!Module::JsonHelper::JsonStringToStruct(m_body, vBody)) {
        ERRLOG("Failed to trans data from json string to volume.");
        return false;
    }
    m_volume = vBody.m_volume;
    return true;
}

Volume VolumeResponse::GetVolume()
{
    return m_volume;
}

OPENSTACK_PLUGIN_NAMESPACE_END