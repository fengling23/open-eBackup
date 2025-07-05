 /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotRequest.h
 * @author
 * @brief 快照信息请求体定义
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef GET_SNAPSHOT_REQUEST_H
#define GET_SNAPSHOT_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class GetSnapshotRequest : public ModelBase {
public:
    GetSnapshotRequest();
    virtual ~GetSnapshotRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    std::string GetSnapshotId() const;

    void SetSnapshotId(const std::string& value);
    bool SnapshotIdIsSet() const;
    void UnsetSnapshotId();
    void SetApiVersion(const std::string apiVersion);
    std::string GetApiVersion() const;
    void SetGroupSnapshotId(const std::string& groupSnapshotId);
    std::string GetGroupSnapshotId() const;

protected:
    std::string m_snapshotId; // 快照ID。
    bool m_snapshotIdIsSet;
    std::string m_apiVersion;
    std::string m_groupSnapshotId;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif