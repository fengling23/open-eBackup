/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file NovaClient.h
 * @author l30048621
 * @brief Nova计算节点Rest接口定义
 * @version 0.1
 * @date 2023-7-19
 */
#ifndef HCS_NOVA_CLIENT_H
#define HCS_NOVA_CLIENT_H
 
#include "log/Log.h"
#include "protect_engines/hcs/api/ecs/model/GetServerListResponse.h"
#include "protect_engines/hcs/api/ecs/model/GetServerListRequest.h"
#include "protect_engines/hcs/utils/HCSTokenMgr.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/openstack/api/nova/NovaClient.h"

using namespace VirtPlugin;
using OpenStackPlugin::NovaClient;
namespace HcsPlugin {
class HcsNovaClient : public NovaClient {
public:
    HcsNovaClient() {};
    ~HcsNovaClient() {};
protected:
    bool UpdateToken(ModelBase &request, std::string &tokenStr);
    bool GetTokenEndPoint(ModelBase &request, std::string &tokenStr, std::string &endpoint) override;
};
 
}

#endif