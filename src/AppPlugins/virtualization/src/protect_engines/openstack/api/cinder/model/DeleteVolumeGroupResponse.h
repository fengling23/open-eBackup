/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file DeleteVolumeGroupResponse.h
 * @author
 * @brief DeleteVolumeGroupResponse
 * @version 0.1
 * @date 2023-2-3
 */
#ifndef DELETE_VOLUMEGROUP_RESPONSE_H
#define DELETE_VOLUMEGROUP_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class DeleteVolumeGroupResponse : public ResponseModel {
public:
    DeleteVolumeGroupResponse() {};
    ~DeleteVolumeGroupResponse() {};
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif // ODELETE_VOLUMEGROUP_RESPONSE_H