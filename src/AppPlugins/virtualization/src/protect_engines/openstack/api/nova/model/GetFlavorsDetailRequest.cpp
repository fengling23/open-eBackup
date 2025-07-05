/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetFlavorsDetailRequest.h
 * @author l30048621
 * @brief 获取flavor
 * @version 0.1
 * @date 2023-8-22
 */
#include "GetFlavorsDetailRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetFlavorsDetailRequest::GetFlavorsDetailRequest() {}
GetFlavorsDetailRequest::~GetFlavorsDetailRequest() {}

Scope GetFlavorsDetailRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType GetFlavorsDetailRequest::GetApiType()
{
    return ApiType::NOVA;
}

OPENSTACK_PLUGIN_NAMESPACE_END
