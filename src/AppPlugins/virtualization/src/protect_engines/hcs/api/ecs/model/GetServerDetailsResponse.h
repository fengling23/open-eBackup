/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsResponse.h
 * @author l00601328
 * @brief EVS获取服务器详情响应模型定义
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef HCS_GET_SERVER_DETAILS_RESPONSE_H
#define HCS_GET_SERVER_DETAILS_RESPONSE_H

#include <vector>
#include "common/JsonHelper.h"
#include "ServerDetail.h"
#include "common/model/ResponseModel.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/openstack/api/nova/model/ServerDetail.h"

using namespace VirtPlugin;
using OpenStackPlugin::ServerDetail;

namespace HcsPlugin {
class GetServerDetailsResponse : public ResponseModel {
public:
    GetServerDetailsResponse();
    ~GetServerDetailsResponse();
    bool Serial();
    ServerDetail GetServerDetails() const;
    std::string GetServerStatus() const;
    std::string GetOsExtstsVmState() const;
    std::string GetSoftDeleteFlag() const;

protected:
    ServerDetail m_serverDetails;

};
}

#endif