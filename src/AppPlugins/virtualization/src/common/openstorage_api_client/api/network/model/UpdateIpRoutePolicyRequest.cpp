/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file UpdateIpRoutePolicyRequest.cpp
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-03-08
 */
#include "UpdateIpRoutePolicyRequest.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

Scope UpdateIpRoutePolicyRequest::GetScopeType() const
{
    return Scope::NONE;
}

ApiType UpdateIpRoutePolicyRequest::GetApiType()
{
    return ApiType::OPENSTORAGE_API;
}

bool UpdateIpRoutePolicyRequest::BuildRequestBody(std::string &body)
{
    RequestBody reqBody;
    reqBody.taskType = m_taskType;
    reqBody.destinationIp = m_destIp;
    std::string reqBodyStr;
    if (!Module::JsonHelper::StructToJsonString(reqBody, reqBodyStr)) {
        ERRLOG("Convert request body to json string failed");
        return false;
    }
    DBGLOG("Update ip route policy body: %s", WIPE_SENSITIVE(reqBodyStr.c_str()));
    body = reqBodyStr;
    return true;
}

void UpdateIpRoutePolicyRequest::SetTaskType(const std::string &type)
{
    m_taskType = type;
}

void UpdateIpRoutePolicyRequest::SetDestIp(const std::string &ip)
{
    m_destIp = ip;
}

std::string UpdateIpRoutePolicyRequest::GetDestIp()
{
    return m_destIp;
}

VIRT_PLUGIN_NAMESPACE_END