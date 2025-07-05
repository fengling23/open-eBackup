/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateGroupSnapShotResponse.h
 
 * @author
 * @brief CreateGroupSnapShotResponse
 * @version 0.1
 * @date 2022-7-11
 */
#ifndef OPENSTACK_CREATE_GROUP_SNAPSHOT_RESPONSE_H
#define OPENSTACK_CREATE_GROUP_SNAPSHOT_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class CreateGroupSnapShotResponse : public ResponseModel {
public:
    CreateGroupSnapShotResponse();
    ~CreateGroupSnapShotResponse();
    bool Serial();
    const GroupSnapShotResponseBody& GetGroupSnapShotDetails() const;
    const std::string GetGroupSnapshotId() const;
 
protected:
    GroupSnapShotResponseBodyMsg m_groupSnapshot;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END

#endif // OPENSTACK_CREATE_GROUPTYPE_RESPONSE_H