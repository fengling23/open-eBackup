/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServicesRequest.cpp
 * @author h00668904
 * @brief  查询所有services
 * @version 0.1
 * @date 2023-02-01
 */

#include "GetServicesRequest.h"
#include "common/token_mgr/TokenDetail.h"
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetServicesRequest::GetServicesRequest() {}

GetServicesRequest::~GetServicesRequest() {}

ApiType GetServicesRequest::GetApiType()
{
    return ApiType::KEYSTONE;
}

Scope GetServicesRequest::GetScopeType() const
{
    return Scope::ADMIN_PROJECT;
}

void GetServicesRequest::SetServiceName(const std::string& name)
{
    m_serviceName = name;
}

std::string GetServicesRequest::GetServiceName() const
{
    return m_serviceName;
}
OPENSTACK_PLUGIN_NAMESPACE_END