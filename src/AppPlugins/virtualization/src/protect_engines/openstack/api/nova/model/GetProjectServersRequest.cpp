/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsRequest.h
 * @author x00515795
 * @brief 获取项目下所有的云主机
 * @version 0.1
 * @date 2022-12-15
 */
#include "GetProjectServersRequest.h"
#include <string>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetProjectServersRequest::GetProjectServersRequest() {}
GetProjectServersRequest::~GetProjectServersRequest() {}

Scope GetProjectServersRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType GetProjectServersRequest::GetApiType()
{
    return ApiType::NOVA;
}

std::string GetProjectServersRequest::GetServerMarker() const
{
    return m_marker;
}

bool GetProjectServersRequest::ServerMarkerIsSet() const
{
    return m_markerIsSet;
}

void GetProjectServersRequest::UnsetServerMarker()
{
    m_markerIsSet = false;
}

void GetProjectServersRequest::SetServerMarker(const std::string& value)
{
    m_marker = value;
    m_markerIsSet = true;
}

int32_t GetProjectServersRequest::GetServerLimit() const
{
    return m_limit;
}

bool GetProjectServersRequest::ServerLimitIsSet() const
{
    return m_limitIsSet;
}

void GetProjectServersRequest::UnsetServerLimit()
{
    m_limitIsSet = false;
}

void GetProjectServersRequest::SetServerLimit(const int32_t& value)
{
    m_limit = value;
    m_limitIsSet = true;
}
OPENSTACK_PLUGIN_NAMESPACE_END
