/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainProjectsRequest.h
 * @author
 * @brief  查询Domain下所有projects
 * @version 0.1
 * @date 2022-12-12
 */

#include "GetDomainProjectsRequest.h"
#include "common/token_mgr/TokenDetail.h"
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetDomainProjectsRequest::GetDomainProjectsRequest() {}

GetDomainProjectsRequest::~GetDomainProjectsRequest() {}

ApiType GetDomainProjectsRequest::GetApiType()
{
    return ApiType::KEYSTONE;
}

Scope GetDomainProjectsRequest::GetScopeType() const
{
    return Scope::ADMIN_PROJECT;
}
OPENSTACK_PLUGIN_NAMESPACE_END