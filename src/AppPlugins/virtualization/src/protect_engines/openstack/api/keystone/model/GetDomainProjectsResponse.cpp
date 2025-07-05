/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainProjectsResponse.cpp
 * @author
 * @brief  查询Domain下所有projects响应体
 * @version 0.1
 * @date 2022-12-12
 */
#include "GetDomainProjectsResponse.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetDomainProjectsResponse::GetDomainProjectsResponse() {}

GetDomainProjectsResponse::~GetDomainProjectsResponse() {}

bool GetDomainProjectsResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("Get domain project response is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_projects)) {
        ERRLOG("Convert response body to projects failed.");
        return false;
    }
    return true;
}

ProjectList GetDomainProjectsResponse::GetProjectList()
{
    return m_projects;
}
OPENSTACK_PLUGIN_NAMESPACE_END