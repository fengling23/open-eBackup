/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetSnapshotListResponse.cpp
 * @author
 * @brief 获取存储池列表信息
 * @version 0.1
 * @date 2023-02-08
 */
#include "GetPoolsResponse.h"
#include "common/utils/Utils.h"
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
GetPoolsResponse::GetPoolsResponse() {}
GetPoolsResponse::~GetPoolsResponse() {}
 
bool GetPoolsResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("GetPoolsResponse body is empty.");
        return false;
    }
    Json::Value bodyVaule;
    if (!Module::JsonHelper::JsonStringToJsonValue(m_body, bodyVaule)) {
        ERRLOG("JsonStringToJsonValue error, str: %s", m_body.c_str());
        return false;
    }
    for (auto &pool : bodyVaule["pools"]) {
        if (pool["capabilities"].isMember("total_capacity_gb") &&
            pool["capabilities"]["total_capacity_gb"].isString()) {
            pool["capabilities"]["total_capacity_gb"] =
                VirtPlugin::Utils::SafeStod(pool["capabilities"]["total_capacity_gb"].asString());
        }
    }
    if (!Module::JsonHelper::JsonValueToStruct(bodyVaule, m_pools)) {
        ERRLOG("Failed to convert jsonvalue storagePool to Struct.");
        return false;
    }
    return true;
}
 
Pools GetPoolsResponse::GetPools() const
{
    return m_pools;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END