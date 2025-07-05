 /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetPoolsResponse.h
 * @author
 * @brief 存储池信息响应体定义
 * @version 0.1
 * @date 2023-02-08
 */
#ifndef GET_POOLS_RESPONSE_H
#define GET_POOLS_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/api/cinder/model/VolumeDetail.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetPoolsResponse : public ResponseModel {
public:
    GetPoolsResponse();
    virtual ~GetPoolsResponse();
    bool Serial();
    Pools GetPools() const;
 
protected:
    Pools  m_pools;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif