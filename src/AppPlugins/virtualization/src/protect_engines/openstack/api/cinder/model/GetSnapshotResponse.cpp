/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotResponse.cpp
 * @author
 * @brief 获取快照信息
 * @version 0.1
 * @date 2022-12-19
 */
#include "GetSnapshotResponse.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetSnapshotResponse::GetSnapshotResponse() {}
GetSnapshotResponse::~GetSnapshotResponse() {}

bool GetSnapshotResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("GetSnapshotResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_snapshot)) {
        ERRLOG("Failed to trans data from json string to server list.");
        return false;
    }
    return true;
}

SnapshotDetailsMsg GetSnapshotResponse::GetSnapshotDetails() const
{
    return m_snapshot;
}

bool GetSnapshotResponse::GroupSnapshotSerial()
{
    if (m_body.empty()) {
        ERRLOG("GetSnapshotResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_groupSnapshot)) {
        ERRLOG("Failed to trans data from json string to server list.");
        return false;
    }
    return true;
}
 
GroupSnapShotDetail GetSnapshotResponse::GetGroupSnapshotDetails() const
{
    return m_groupSnapshot;
}
 
std::string GetSnapshotResponse::GetGroupSnapshotStatus() const
{
    return m_groupSnapshot.m_groupSnapshot.m_status;
}

std::string GetSnapshotResponse::GetSnapShotStatus() const
{
    return m_snapshot.m_snapshotDetails.m_status;
}

std::string GetSnapshotResponse::GetProviderAuth()
{
    return m_snapshot.m_snapshotDetails.m_storageProviderAuth;
}

OPENSTACK_PLUGIN_NAMESPACE_END
