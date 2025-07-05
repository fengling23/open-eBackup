/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsRequest.cpp
 * @author l00476956
 * @brief 获取Openstack计算节点详情请求模型定义
 * @version 0.1
 * @date 2022-07-25
 */
 
#include "GetServerDetailsRequest.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
GetServerDetailsRequest::GetServerDetailsRequest() : m_serverId(""), m_serverIdIsSet(false)
{}
 
GetServerDetailsRequest::~GetServerDetailsRequest() {}
 
Scope GetServerDetailsRequest::GetScopeType() const
{
    return Scope::PROJECT;
}
 
ApiType GetServerDetailsRequest::GetApiType()
{
    return ApiType::NOVA;
}
 
std::string GetServerDetailsRequest::GetServerId() const
{
    return m_serverId;
}
 
void GetServerDetailsRequest::SetServerId(const std::string& value)
{
    m_serverId = value;
    m_serverIdIsSet = true;
}
 
bool GetServerDetailsRequest::ServerIdIsSet() const
{
    return m_serverIdIsSet;
}
 
void GetServerDetailsRequest::UnsetServerId()
{
    m_serverIdIsSet = false;
}

OPENSTACK_PLUGIN_NAMESPACE_END