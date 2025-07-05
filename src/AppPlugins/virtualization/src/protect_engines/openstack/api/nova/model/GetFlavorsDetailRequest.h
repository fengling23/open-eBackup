/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetFlavorsDetailRequest.h
 * @author l30048621
 * @brief 创建flavor
 * @version 0.1
 * @date 2023-8-22
 */
#ifndef GET_FLAVORS_DETAIL_REQUEST_REQUEST_H
#define GET_FLAVORS_DETAIL_REQUEST_REQUEST_H
 
#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetFlavorsDetailRequest : public ModelBase {
public:
    GetFlavorsDetailRequest();
    ~GetFlavorsDetailRequest();
 
    virtual Scope GetScopeType() const override;
    ApiType GetApiType() override;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif