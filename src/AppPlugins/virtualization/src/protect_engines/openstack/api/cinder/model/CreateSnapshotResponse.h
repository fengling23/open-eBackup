/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateSnapshotResponse.h
 * @author
 * @brief CreateSnapshotResponse
 * @version 0.1
 * @date 2022-7-11
 */
#ifndef OPENSTACK_CREATE_SNAPSHOT_RESPONSE_H
#define OPENSTACK_CREATE_SNAPSHOT_RESPONSE_H

#include "SnapshotDetails.h"
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class CreateSnapshotResponse : public ResponseModel {
public:
    CreateSnapshotResponse();
    virtual ~CreateSnapshotResponse();

    bool Serial();
    const SnapshotDetailsMsg& GetSnapshotDetails() const;

protected:
    SnapshotDetailsMsg m_snapshot;
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif // CREATE_SNAPSHOT_RESPONSE_H