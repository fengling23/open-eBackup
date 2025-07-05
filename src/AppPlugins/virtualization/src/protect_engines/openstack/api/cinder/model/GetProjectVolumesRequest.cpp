/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsRequest.h
 * @author x00515795
 * @brief 获取项目下所有的云主机
 * @version 0.1
 * @date 2022-12-15
 */
#include "GetProjectVolumesRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetProjectVolumesRequest::GetProjectVolumesRequest() {}
GetProjectVolumesRequest::~GetProjectVolumesRequest() {}

Scope GetProjectVolumesRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType GetProjectVolumesRequest::GetApiType()
{
    return ApiType::CINDER;
}

int32_t GetProjectVolumesRequest::GetVolumeOffSet() const
{
    return m_offset;
}
void GetProjectVolumesRequest::SetVolumeOffset(int32_t offset)
{
    m_offset = offset;
    m_offstIsSet = true;
}
bool GetProjectVolumesRequest::GetVolumeOffsetIsSet() const
{
    return m_offstIsSet;
}
int32_t GetProjectVolumesRequest::GetVolumeLimit() const
{
    return m_limit;
}
void GetProjectVolumesRequest::SetVolumeLimit(int32_t limit)
{
    m_limit = limit;
    m_limitIsSet = true;
}
bool GetProjectVolumesRequest::GetVolumeLimitIsSet() const
{
    return m_limitIsSet;
}

void GetProjectVolumesRequest::SetSnapShotId(const std::string &snapshotId)
{
    m_snapshotId = snapshotId;
}

std::string GetProjectVolumesRequest::GetSnapShotId() const
{
    return m_snapshotId;
}

void GetProjectVolumesRequest::SetVolumeStatus(const std::string &status)
{
    m_volumeStatus = status;
}
std::string GetProjectVolumesRequest::GetVolumeStatus() const
{
    return m_volumeStatus;
}
OPENSTACK_PLUGIN_NAMESPACE_END
