/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetFlavorsDetailResponse.h
 * @author l30048621
 * @brief Nova计算节点详情响应消息模型
 * @version 0.1
 * @date 2023-8-24
 */
#ifndef OPENSTACK_GET_FLAVORS_DETAIL_RESPONSE_H
#define OPENSTACK_GET_FLAVORS_DETAIL_RESPONSE_H
 
#include <vector>
#include "common/JsonHelper.h"
#include "ServerDetail.h"
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "ServerDetail.h"
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetFlavorsDetailResponse : public VirtPlugin::ResponseModel {
public:
    GetFlavorsDetailResponse();
    
    ~GetFlavorsDetailResponse();
    bool Serial();
    ServerFlavorList GetFlavorsDetail() const;
 
protected:
    ServerFlavorList m_flavors;
};
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif