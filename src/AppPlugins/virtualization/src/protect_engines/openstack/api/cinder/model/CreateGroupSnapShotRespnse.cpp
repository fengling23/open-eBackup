/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateGroupSnapShotResponse.cpp
 * @author
 * @brief CreateGroupSnapShotResponse
 * @version 0.1
 * @date 2023-2-27
 */
#include <common/JsonHelper.h>
#include "CreateGroupSnapShotResponse.h"
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
CreateGroupSnapShotResponse::CreateGroupSnapShotResponse() {}
 
CreateGroupSnapShotResponse::~CreateGroupSnapShotResponse() {}
 
bool CreateGroupSnapShotResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("CreateGroupSnapShotResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_groupSnapshot)) {
        ERRLOG("Failed to trans data from json string to snapshot.");
        return false;
    }
    return true;
}
 
const GroupSnapShotResponseBody& CreateGroupSnapShotResponse::GetGroupSnapShotDetails() const
{
    return m_groupSnapshot.m_groupSnapshot;
}
 
const std::string CreateGroupSnapShotResponse::GetGroupSnapshotId() const
{
    return m_groupSnapshot.m_groupSnapshot.m_id;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END