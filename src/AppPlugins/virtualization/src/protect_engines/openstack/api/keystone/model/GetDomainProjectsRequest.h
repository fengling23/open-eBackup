/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainProjects.h
 * @author
 * @brief  查询Domain下所有projects
 * @version 0.1
 * @date 2022-12-12
 */
#ifndef KEYSTONE_GET_PROJECTS_REQUEST_H
#define KEYSTONE_GET_PROJECTS_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
using VirtPlugin::ModelBase;
using VirtPlugin::Scope;
using VirtPlugin::ApiType;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetDomainProjectsRequest : public ModelBase {
public:
    GetDomainProjectsRequest();
    ~GetDomainProjectsRequest();

    virtual Scope GetScopeType() const override;

    virtual ApiType GetApiType() override;

protected:
    Scope m_scopeType;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif