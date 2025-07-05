/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 * @date 2023-08-23
 */
#include "GetNetworksResponse.h"
#include <common/JsonHelper.h>
#include "log/Log.h"

using namespace VirtPlugin;

namespace {
const std::string MODULE_NAME = "GetNetworksResponse";
}
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
GetNetworksResponse::GetNetworksResponse() {}
GetNetworksResponse::~GetNetworksResponse() {}
 
bool GetNetworksResponse::Serial()
{
    if (m_body.empty()) {
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_networks)) {
        ERRLOG("Failed to trans data from json string to struct.");
        return false;
    }
    return true;
}

Networks GetNetworksResponse::GetNetworks() const
{
    return m_networks;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END