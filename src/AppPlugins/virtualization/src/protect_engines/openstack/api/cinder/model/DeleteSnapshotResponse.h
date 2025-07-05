/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file DeleteSnapshotResponse.h
 * @author
 * @brief DeleteSnapshotResponse
 * @version 0.1
 * @date 2022-7-11
 */
#ifndef OPENSTACK_DELETE_SNAPSHOT_RESPONSE_H
#define OPENSTACK_DELETE_SNAPSHOT_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class DeleteSnapshotResponse : public ResponseModel {
public:
    DeleteSnapshotResponse() {}
    virtual ~DeleteSnapshotResponse() {}
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif // DELETE_SNAPSHOT_RESPONSE_H