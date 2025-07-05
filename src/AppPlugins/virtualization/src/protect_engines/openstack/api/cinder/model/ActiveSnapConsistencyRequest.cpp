/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ActiveSnapConsistencyRequest.cpp
 * @author
 * @brief ActiveSnapConsistencyRequest
 * @version 0.1
 * @date 2022-10-25
 */
#include "ActiveSnapConsistencyRequest.h"

namespace OpenStackPlugin {

ActiveSnapConsistencyRequest::ActiveSnapConsistencyRequest() {}

ActiveSnapConsistencyRequest::~ActiveSnapConsistencyRequest() {}

Scope ActiveSnapConsistencyRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType ActiveSnapConsistencyRequest::GetApiType()
{
    return ApiType::CINDER;
}

void ActiveSnapConsistencyRequest::SetVolUUID(const std::string &uuid)
{
    m_volUUID = uuid;
}

void ActiveSnapConsistencyRequest::SetSnapProviderLocationList(const std::vector<std::string> &snapProvicerLocation)
{
    m_snapProviderLocationList = snapProvicerLocation;
}

std::string ActiveSnapConsistencyRequest::GetVolUUID()
{
    return m_volUUID;
}

std::vector<std::string> ActiveSnapConsistencyRequest::GetSnapProviderLocationList()
{
    return m_snapProviderLocationList;
}
}