/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file DeleteSnapshotRequest.cpp
 * @author
 * @brief DeleteSnapshotRequest
 * @version 0.1
 * @date 2022-7-11
 */
#include "DeleteSnapshotRequest.h"
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
DeleteSnapshotRequest::DeleteSnapshotRequest() {}
 
DeleteSnapshotRequest::~DeleteSnapshotRequest() {}
 
Scope DeleteSnapshotRequest::GetScopeType() const
{
    return m_scope;
}
 
ApiType DeleteSnapshotRequest::GetApiType()
{
    return m_apiType;
}
 
std::string DeleteSnapshotRequest::GetSnapshotId() const
{
    return m_snapshotId;
}
 
bool DeleteSnapshotRequest::SnapshotIdIsSet() const
{
    return m_snapshotIdIsSet;
}
 
void DeleteSnapshotRequest::UnsetSnapshotId()
{
    m_snapshotIdIsSet = false;
}
 
void DeleteSnapshotRequest::SetSnapshotId(const std::string& id)
{
    m_snapshotId = id;
    m_snapshotIdIsSet = true;
}

void DeleteSnapshotRequest::SetGroupSnapshotId(const std::string& groupSnapshotId)
{
    m_groupSnapshotId = groupSnapshotId;
}

std::string DeleteSnapshotRequest::GetGroupSnapshotId() const
{
    return m_groupSnapshotId;
}
 
void DeleteSnapshotRequest::SetApiVersion(const std::string &apiVersion)
{
    m_apiVersion = apiVersion;
}
 
std::string DeleteSnapshotRequest::GetApiVersion() const
{
    return m_apiVersion;
}
OPENSTACK_PLUGIN_NAMESPACE_END