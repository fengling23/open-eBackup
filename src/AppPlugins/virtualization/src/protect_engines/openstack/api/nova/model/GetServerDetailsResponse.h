/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsResponse.h
 * @author l00476956
 * @brief Nova计算节点详情响应消息模型
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef OPENSTACK_GET_SERVER_DETAILS_RESPONSE_H
#define OPENSTACK_GET_SERVER_DETAILS_RESPONSE_H
 
#include <vector>
#include "common/JsonHelper.h"
#include "ServerDetail.h"
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "ServerDetail.h"
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetServerDetailsResponse : public VirtPlugin::ResponseModel {
public:
    GetServerDetailsResponse();
    
    ~GetServerDetailsResponse();
    bool Serial();
    ServerDetail GetServerDetails() const;
    std::string GetServerStatus() const;
    std::string GetOsExtstsVmState() const;
 
protected:
    ServerDetail m_serverDetails;
};
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif