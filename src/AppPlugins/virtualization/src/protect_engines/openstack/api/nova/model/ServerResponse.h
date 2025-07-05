/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ServerResponse.h
 * @author h00668904
 * @brief server相关，通用的回复
 * @version 0.1
 * @date 2022-12-28
 */
#ifndef OPENSTACK_SERVER_RESPONSE_H
#define OPENSTACK_SERVER_RESPONSE_H

#include <string>
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class ServerResponse : public ResponseModel {
public:
    ServerResponse() {}
    ~ServerResponse() {}
};

OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif