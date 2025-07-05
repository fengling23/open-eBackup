/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetTokenRequest.h
 * @author
 * @brief token查询请求类
 * @version 0.1
 * @date 2022-12-12
 */
#ifndef OPENSTACK_GET_TOKNE_REQUEST_H
#define OPENSTACK_GET_TOKNE_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
using VirtPlugin::Scope;
using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetTokenRequest : public ModelBase {
public:
    GetTokenRequest();
    ~GetTokenRequest();

    virtual Scope GetScopeType() const override;

    virtual ApiType GetApiType() override;

    void SetScopeType(const Scope &value);

protected:
    Scope m_scopeType;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif