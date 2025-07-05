/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 * @author l30048621
 * @date 2023-8-23
 */
#ifndef GET_NETWORKS_RESPONSE_H
#define GET_NETWORKS_RESPONSE_H

#include <string>
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/api/neutron/model/NetworkDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class GetNetworksResponse : public ResponseModel {
public:
    GetNetworksResponse();
    ~GetNetworksResponse();

    bool Serial();
    Networks GetNetworks() const;

protected:
    Networks m_networks;
};

OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif