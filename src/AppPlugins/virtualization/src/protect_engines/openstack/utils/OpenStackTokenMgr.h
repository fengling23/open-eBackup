/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * @Author: your name
 * @Date: 2022-11-29 15:14:38
 * @LastEditTime: 2022-12-07 16:10:57
 * @LastEditors: Please set LastEditors
 * @Description: In User Settings Edit
 * @FilePath: \VirtualizationFrame\plugins\virtualization\src\protect_engines\openstack\utils\OpenStackTokenMgr.h
 */
#ifndef OPENSTACK_TOKEN_MGR_H
#define OPENSTACK_TOKEN_MGR_H
#include <mutex>
#include "common/token_mgr/BaseTokenMgr.h"
#include "common/token_mgr/GetTokenResponse.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

#include "curl_http/HttpStatus.h"

using VirtPlugin::BaseTokenMgr;
using VirtPlugin::ModelBase;
using VirtPlugin::GetTokenResponse;
using VirtPlugin::TokenInfo;

namespace OpenStackPlugin {
class OpenStackTokenMgr : public BaseTokenMgr {
public:
    OpenStackTokenMgr() {};
    ~OpenStackTokenMgr() {};
    static OpenStackTokenMgr& GetInstance();
    bool ReacquireToken(ModelBase &model, std::string &tokenValue) override;
    
protected:
    bool ParseEndpoint(ModelBase &model, const TokenInfo &tokenInfo, std::string &endPoint);
    std::string GetTokenKey(ModelBase &model);
    int GetTimeDiffWithGMT();
};
}

#endif