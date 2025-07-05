/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetProjectServersResponse.h
 * @author x00515795
 * @brief 获取项目下所有的云主机
 * @version 0.1
 * @date 2022-12-15
 */
#ifndef GET_PROJECT_SERVERS_RESPONSE_H
#define GET_PROJECT_SERVERS_RESPONSE_H

#include <string>
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/api/nova/model/ServerDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetProjectServersResponse : public ResponseModel {
public:
    GetProjectServersResponse();
    ~GetProjectServersResponse();

    bool Serial();
    ServerList GetProjectServerList();

protected:
    ServerList m_serverList;
};

OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif