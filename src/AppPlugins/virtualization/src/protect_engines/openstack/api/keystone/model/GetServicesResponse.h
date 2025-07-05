/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServicesResponse.h
 * @author
 * @brief  查询所有services
 * @version 0.1
 * @date 2022-02-01
 */
#ifndef KEYSTONE_GET_SERVICES_RESPONSE_H
#define KEYSTONE_GET_SERVICES_RESPONSE_H

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/common/Structs.h"

using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class GetServicesResponse : public ResponseModel {
public:
    GetServicesResponse();
    ~GetServicesResponse();

    bool Serial();
    Services GetServices();

protected:
    Services m_services;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif