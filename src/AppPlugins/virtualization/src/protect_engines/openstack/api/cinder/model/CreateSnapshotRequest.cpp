/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateSnapshotRequest.cpp
 * @author
 * @brief CreateSnapshotRequest
 * @version 0.1
 * @date 2022-7-11
 */

#include "CreateSnapshotRequest.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

CreateSnapshotRequest::CreateSnapshotRequest() {}

CreateSnapshotRequest::~CreateSnapshotRequest() {}

Scope CreateSnapshotRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType CreateSnapshotRequest::GetApiType()
{
    return m_apiType;
}

CreateSnapshotRequestBodyMsg CreateSnapshotRequest::GetBody() const
{
    return m_body;
}

bool CreateSnapshotRequest::BodyIsSet() const
{
    return m_bodyIsSet;
}

void CreateSnapshotRequest::UnsetBody()
{
    m_bodyIsSet = false;
}

void CreateSnapshotRequest::SetBody(const CreateSnapshotRequestBodyMsg& body)
{
    m_body = body;
    m_bodyIsSet = true;
}
OPENSTACK_PLUGIN_NAMESPACE_END