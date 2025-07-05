/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsRequest.h
 * @author l00476956
 * @brief 获取Openstack计算节点详情请求模型定义
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef OPENSTACK_GET_SERVER_DETAILS_REQUEST_H
#define OPENSTACK_GET_SERVER_DETAILS_REQUEST_H
 
#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "common/token_mgr/TokenDetail.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetServerDetailsRequest : public VirtPlugin::ModelBase {
public:
    GetServerDetailsRequest();
    ~GetServerDetailsRequest();
 
    virtual VirtPlugin::Scope GetScopeType() const override;
    VirtPlugin::ApiType GetApiType() override;
 
    std::string GetServerId() const;
    bool ServerIdIsSet() const;
    void UnsetServerId();
    void SetServerId(const std::string& value);
 
protected:
    std::string m_serverId;
    bool m_serverIdIsSet;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif