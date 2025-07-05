/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file CreateServerRequest.h
 * @author l30048621
 * @brief 创建虚拟机
 * @version 0.1
 * @date 2023-8-23
 */
#ifndef CREATE_SERVER_REQUEST_REQUEST_H
#define CREATE_SERVER_REQUEST_REQUEST_H
 
#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class CreateServerRequest : public ModelBase {
public:
    CreateServerRequest();
    ~CreateServerRequest();
 
    virtual Scope GetScopeType() const override;
    ApiType GetApiType() override;

    std::string GetBody() const;
    bool BodyIsSet() const;
    void UnsetBody();
    void SetBody(const std::string& body);

protected:
    bool m_bodyIsSet;
    std::string m_body;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif