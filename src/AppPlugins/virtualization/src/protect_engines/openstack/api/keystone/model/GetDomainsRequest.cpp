/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainProjectsRequest.h
 * @author
 * @brief  查询Domain下所有projects
 * @version 0.1
 * @date 2022-12-12
 */

#include "GetDomainsRequest.h"
#include "common/token_mgr/TokenDetail.h"
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetDomainsRequest::GetDomainsRequest() {}

GetDomainsRequest::~GetDomainsRequest() {}

ApiType GetDomainsRequest::GetApiType()
{
    return ApiType::KEYSTONE;
}

Scope GetDomainsRequest::GetScopeType() const
{
    return Scope::ADMIN_PROJECT;
}
OPENSTACK_PLUGIN_NAMESPACE_END