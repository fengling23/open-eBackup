/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotRequest.cpp
 * @author
 * @brief 获取快照ID
 * @version 0.1
 * @date 2022-12-15
 */
#include "GetSnapshotRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetSnapshotRequest::GetSnapshotRequest() : m_snapshotId(""), m_snapshotIdIsSet(false)
{}

GetSnapshotRequest::~GetSnapshotRequest() {}

Scope GetSnapshotRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType GetSnapshotRequest::GetApiType()
{
    return ApiType::CINDER;
}

std::string GetSnapshotRequest::GetSnapshotId() const
{
    return m_snapshotId;
}

void GetSnapshotRequest::SetSnapshotId(const std::string& value)
{
    m_snapshotId = value;
    m_snapshotIdIsSet = true;
}

bool GetSnapshotRequest::SnapshotIdIsSet() const
{
    return m_snapshotIdIsSet;
}

void GetSnapshotRequest::UnsetSnapshotId()
{
    m_snapshotIdIsSet = false;
}

void GetSnapshotRequest::SetApiVersion(const std::string apiVersion)
{
    m_apiVersion = apiVersion;
}
 
std::string GetSnapshotRequest::GetApiVersion() const
{
    return m_apiVersion;
}
 
void GetSnapshotRequest::SetGroupSnapshotId(const std::string& groupSnapshotId)
{
    m_groupSnapshotId = groupSnapshotId;
}
 
std::string GetSnapshotRequest::GetGroupSnapshotId() const
{
    return m_groupSnapshotId;
}

OPENSTACK_PLUGIN_NAMESPACE_END