/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file NeutronClient.h
 * @author l30048621
 * @brief Neutron网络节点Rest接口定义
 * @version 0.1
 * @date 2023-8-23
 */
#ifndef OPENSTACK_NEUTRON_CLIENT_H
#define OPENSTACK_NEUTRON_CLIENT_H
 
#include "log/Log.h"
#include "protect_engines/openstack/utils/OpenStackTokenMgr.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/api/neutron/model/GetNetworksRequest.h"
#include "protect_engines/openstack/api/neutron/model/GetNetworksResponse.h"
#include "common/client/RestClient.h"

using VirtPlugin::RestClient;
using VirtPlugin::RequestInfo;
using VirtPlugin::SUCCESS;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN


class NeutronClient : RestClient {
public:
    NeutronClient() {};
    ~NeutronClient() {};
    bool CheckParams(ModelBase &model) override;

    std::shared_ptr<GetNetworksResponse> GetNetworks(GetNetworksRequest &request);

protected:
    virtual bool UpdateToken(ModelBase &request, std::string &tokenStr);
    virtual bool GetTokenEndPoint(ModelBase &request, std::string &tokenStr, std::string &endpoint);
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif