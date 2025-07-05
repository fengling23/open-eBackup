/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file VolumeGroupResponse.h
 * @author
 * @brief 创建卷组消息响应体
 * @version 0.1
 * @date 2022-12-19
 */
#include "VolumeGroupResponse.h"
OPENSTACK_PLUGIN_NAMESPACE_BEGIN

VolumeGroupResponse::VolumeGroupResponse() {}
VolumeGroupResponse::~VolumeGroupResponse() {}

bool VolumeGroupResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("VolumeGroupResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_group)) {
        ERRLOG("Failed to trans data from json string to group.");
        return false;
    }
    return true;
}

const VolumeGroupResponseBodyMsg& VolumeGroupResponse::GetGroupResponseBody() const
{
    return m_group;
}

std::string VolumeGroupResponse::GetGroupID() const
{
    return m_group.m_group.m_id;
}
 
std::string VolumeGroupResponse::GetGroupStatus() const
{
    return m_group.m_group.m_status;
}

OPENSTACK_PLUGIN_NAMESPACE_END