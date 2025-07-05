/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServicesRequest.h
 * @author h00668904
 * @brief  查询所有services
 * @version 0.1
 * @date 2022-02-01
 */
#ifndef KEYSTONE_GET_SERVICES_REQUEST_H
#define KEYSTONE_GET_SERVICES_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::Scope;
using VirtPlugin::ApiType;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetServicesRequest : public ModelBase {
public:
    GetServicesRequest();
    ~GetServicesRequest();

    virtual Scope GetScopeType() const override;

    virtual ApiType GetApiType() override;

    std::string GetServiceName() const;
    void SetServiceName(const std::string& type);

protected:
    Scope m_scopeType;
    std::string m_serviceName;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif