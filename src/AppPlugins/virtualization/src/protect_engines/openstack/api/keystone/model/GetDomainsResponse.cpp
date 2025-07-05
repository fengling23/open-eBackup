/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainProjectsResponse.cpp
 * @author
 * @brief  查询Domain下所有projects响应体
 * @version 0.1
 * @date 2022-12-12
 */
#include "GetDomainsResponse.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
GetDomainsResponse::GetDomainsResponse() {}
GetDomainsResponse::~GetDomainsResponse() {}

bool GetDomainsResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("Get domain response is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_domains)) {
        ERRLOG("Convert response body to domain object failed.");
        return false;
    }
    return true;
}

DomainInfo GetDomainsResponse::GetDomainList()
{
    return m_domains;
}
OPENSTACK_PLUGIN_NAMESPACE_END