/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GroupTypeResponse.cpp
 * @author
 * @brief GroupTypeResponse
 * @version 0.1
 * @date 2023-2-8
 */
#include "GroupTypeResponse.h"
#include <common/JsonHelper.h>
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
GroupTypeResponse::GroupTypeResponse() {}
 
GroupTypeResponse::~GroupTypeResponse() {}
 
bool GroupTypeResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("GroupTypeResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_groupTypeBody)) {
        ERRLOG("Failed to trans data from json string to snapshot.");
        return false;
    }
    return true;
}
 
const GroupTypeResponseBodyMsg &GroupTypeResponse::GetGroupTypeBody() const
{
    return m_groupTypeBody;
}
 
std::string GroupTypeResponse::GetGroupTypeId() const
{
    return m_groupTypeBody.m_groupType.m_id;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END
