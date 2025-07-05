/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsRequest.h
 * @author x00515795
 * @brief 获取项目下所有的云主机
 * @version 0.1
 * @date 2022-12-19
 */
#include "GetProjectVolumesResponse.h"
OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetProjectVolumesResponse::GetProjectVolumesResponse() {}
GetProjectVolumesResponse::~GetProjectVolumesResponse() {}

bool GetProjectVolumesResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("GetProjectVolumesResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_volumeList)) {
        ERRLOG("Failed to trans data from json string to server list.");
        return false;
    }
    return true;
}

VolumeList GetProjectVolumesResponse::GetProjectVolumes()
{
    return m_volumeList;
}

OPENSTACK_PLUGIN_NAMESPACE_END