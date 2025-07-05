/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file AttachServerVolumeResponse.cpp
 * @author
 * @brief 挂载卷到主机消息响应体
 * @version 0.1
 * @date 2022-07-25
 */
#include "AttachServerVolumeResponse.h"
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
AttachServerVolumeResponse::AttachServerVolumeResponse() {}
AttachServerVolumeResponse::~AttachServerVolumeResponse() {}
 
bool AttachServerVolumeResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("AttachServerVolumeResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_volume)) {
        ERRLOG("Failed to trans data from json string to server list.");
        return false;
    }
    return true;
}
 
AttachVolumeDetail AttachServerVolumeResponse::GetServerAttachVolume()
{
    return m_volume;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END