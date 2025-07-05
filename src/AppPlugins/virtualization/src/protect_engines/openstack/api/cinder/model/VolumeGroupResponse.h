/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file VolumeGroupResponse.h
 * @author
 * @brief VolumeGroupResponse
 * @version 0.1
 * @date 2022-7-11
 */
#ifndef OPENSTACK_CREATE_VOLUMEGROUP_RESPONSE_H
#define OPENSTACK_CREATE_VOLUMEGROUP_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class VolumeGroupResponse : public ResponseModel {
public:
    VolumeGroupResponse();
    ~VolumeGroupResponse();

    bool Serial();
    const VolumeGroupResponseBodyMsg& GetGroupResponseBody() const;
    std::string GetGroupID() const;
    std::string GetGroupStatus() const;

private:
    VolumeGroupResponseBodyMsg m_group;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif // OPENSTACK_CREATE_GROUPTYPE_RESPONSE_H