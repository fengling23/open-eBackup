/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateServerResponse.h
 * @author l30048621
 * @brief 创建虚拟机响应体
 * @version 0.1
 * @date 2023-8-23
 */
#ifndef CREATE_SERVER_RESPONSE_H
#define CREATE_SERVER_RESPONSE_H

#include <string>
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/api/nova/model/ServerDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class CreateServerResponse : public ResponseModel {
public:
    CreateServerResponse();
    ~CreateServerResponse();

    bool Serial();
    ServerDetail GetServerDetail() const;

protected:
    ServerDetail m_serverDetail;
};

OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif