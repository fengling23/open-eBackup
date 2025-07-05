/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file UpdateVolumeBootableResponse.h
 * @author
 * @brief 更改卷可启动字段响应体
 * @version 0.1
 * @date 2023-8-22
 */
#ifndef OPENSTACK_UPDATE_VOLUME_BOOTABLE_RESPONSE_H
#define OPENSTACK_UPDATE_VOLUME_BOOTABLE_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class UpdateVolumeBootableResponse : public ResponseModel {
public:
    UpdateVolumeBootableResponse() {}
    ~UpdateVolumeBootableResponse() {}
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif