/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 * @author l30048621
 * @brief 获取网络
 * @date 2023-8-23
 */
#ifndef GET_NETWORKS_REQUEST_H
#define GET_NETWORKS_REQUEST_H
 
#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetNetworksRequest : public ModelBase {
public:
    GetNetworksRequest();
    ~GetNetworksRequest();
 
    virtual Scope GetScopeType() const override;
    ApiType GetApiType() override;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif