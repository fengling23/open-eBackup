/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateVolumeRequest.cpp
 * @author h00668904
 * @brief 创建新卷
 * @version 0.1
 * @date 2022-12-19
 */
#include "VolumeRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

VolumeRequest::VolumeRequest() {}
VolumeRequest::~VolumeRequest() {}

Scope VolumeRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType VolumeRequest::GetApiType()
{
    return ApiType::CINDER;
}

void VolumeRequest::SetNewVolumeInfo(const VolumeRequestBody& confInfo)
{
    m_newVolumeConfInfo = confInfo;
}

bool VolumeRequest::BuildCreateBody(std::string& reqBody)
{
    if (!Module::JsonHelper::StructToJsonString(m_newVolumeConfInfo, reqBody)) {
        ERRLOG("Convert new VolumeConfInfo to json string failed");
        return false;
    }
    return true;
}

std::string VolumeRequest::GetVolumeId() const
{
    return m_volumeId;
}

void VolumeRequest::SetVolumeId(const std::string& volumeId)
{
    m_volumeId = volumeId;
}

void VolumeRequest::SetBody(std::string body)
{
    m_body = body;
}
 
std::string VolumeRequest::GetBody()
{
    return m_body;
}

OPENSTACK_PLUGIN_NAMESPACE_END
