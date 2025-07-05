/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetTokenRequest.cpp
 * @author
 * @brief token查询请求类
 * @version 0.1
 * @date 2022-07-08
 */

#include "GetTokenRequest.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetTokenRequest::GetTokenRequest() {}

GetTokenRequest::~GetTokenRequest() {}

void GetTokenRequest::SetScopeType(const Scope &value)
{
    m_scopeType = value;
}

Scope GetTokenRequest::GetScopeType() const
{
    return m_scopeType;
}

ApiType GetTokenRequest::GetApiType()
{
    return ApiType::KEYSTONE;
}
OPENSTACK_PLUGIN_NAMESPACE_END