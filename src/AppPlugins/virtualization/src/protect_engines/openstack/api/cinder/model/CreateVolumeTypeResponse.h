/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file
 * @author
 * @brief CreateVolumeTypeResponse
 * @version 0.1
 * @date 2022-7-11
 */
#ifndef OPENSTACK_CREATE_VOLUMETYPE_RESPONSE_H
#define OPENSTACK_CREATE_VOLUMETYPE_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class CreateVolumeTypeResponse : public ResponseModel {
public:
    CreateVolumeTypeResponse() {};
    ~CreateVolumeTypeResponse() {};
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif // OPENSTACK_CREATE_GROUPTYPE_RESPONSE_H