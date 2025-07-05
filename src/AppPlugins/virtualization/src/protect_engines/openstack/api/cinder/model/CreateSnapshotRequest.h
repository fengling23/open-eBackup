/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateSnapShotRequest.h
 * @author
 * @brief CreateSnapShotRequest
 * @version 0.1
 * @date 2022-7-11
 */
#ifndef OPENSTACK_CREATE_SNAPSHOT_REQUEST_H
#define OPENSTACK_CREATE_SNAPSHOT_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "SnapshotDetails.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class CreateSnapshotRequest : public ModelBase {
public:
    CreateSnapshotRequest();
    virtual ~CreateSnapshotRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    CreateSnapshotRequestBodyMsg GetBody() const;
    bool BodyIsSet() const;
    void UnsetBody();
    void SetBody(const CreateSnapshotRequestBodyMsg& body);

protected:
    CreateSnapshotRequestBodyMsg m_body;
    bool m_bodyIsSet { false };
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif // CREATE_SNAPSHOT_REQUEST_H