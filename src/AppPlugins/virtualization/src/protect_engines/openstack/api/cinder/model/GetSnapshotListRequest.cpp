/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotListRequest.cpp
 * @author
 * @brief 获取快照ID
 * @version 0.1
 * @date 2023-02-08
 */
#include "GetSnapshotListRequest.h"
#include <string>
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetSnapshotListRequest::GetSnapshotListRequest()
{}
 
GetSnapshotListRequest::~GetSnapshotListRequest() {}
 
Scope GetSnapshotListRequest::GetScopeType() const
{
    return Scope::PROJECT;
}
 
ApiType GetSnapshotListRequest::GetApiType()
{
    return ApiType::CINDER;
}

std::string GetSnapshotListRequest::GetVolumeId() const
{
    return m_volumeId;
}

void GetSnapshotListRequest::SetVolumeId(const std::string &volumeId)
{
    m_volumeId = volumeId;
}
OPENSTACK_PLUGIN_NAMESPACE_END