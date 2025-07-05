/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainsRequest.h
 * @author
 * @brief  查询云平台所有Domain列表请求体
 * @version 0.1
 * @date 2023-3-14
 */
#ifndef KEYSTONE_GET_DOMAINS_REQUEST_H
#define KEYSTONE_GET_DOMAINS_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
using VirtPlugin::ModelBase;
using VirtPlugin::Scope;
using VirtPlugin::ApiType;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetDomainsRequest : public ModelBase {
public:
    GetDomainsRequest();
    ~GetDomainsRequest();

    virtual Scope GetScopeType() const override;

    virtual ApiType GetApiType() override;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif