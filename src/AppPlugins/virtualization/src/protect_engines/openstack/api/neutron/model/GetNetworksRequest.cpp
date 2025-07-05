/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * @author l30048621
 * @brief 获取网络
 * @date 2023-8-23
 */
#include "GetNetworksRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetNetworksRequest::GetNetworksRequest() {}
GetNetworksRequest::~GetNetworksRequest() {}

Scope GetNetworksRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType GetNetworksRequest::GetApiType()
{
    return ApiType::NEUTRON;
}

OPENSTACK_PLUGIN_NAMESPACE_END
