 /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotResponse.h
 * @author
 * @brief 快照信息响应体定义
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef GET_SNAPSHOT_RESPONSE_H
#define GET_SNAPSHOT_RESPONSE_H

#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "SnapshotDetails.h"

using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class GetSnapshotResponse : public ResponseModel {
public:
    GetSnapshotResponse();
    virtual ~GetSnapshotResponse();
    bool Serial();
    bool GroupSnapshotSerial();
    SnapshotDetailsMsg GetSnapshotDetails() const;
    GroupSnapShotDetail GetGroupSnapshotDetails() const;
    std::string GetGroupSnapshotStatus() const;
    std::string GetSnapShotStatus() const;
    std::string GetProviderAuth();

protected:
    SnapshotDetailsMsg m_snapshot;
    GroupSnapShotDetail m_groupSnapshot;
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif
