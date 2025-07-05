 /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotListRequest.h
 * @author
 * @brief 快照信息请求体定义
 * @version 0.1
 * @date 2023-02-08
 */
#ifndef GET_SNAPSHOT_LIST_REQUEST_H
#define GET_SNAPSHOT_LIST_REQUEST_H
 
#include "common/model/ModelBase.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetSnapshotListRequest : public ModelBase {
public:
    GetSnapshotListRequest();
    virtual ~GetSnapshotListRequest();
 
    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;
    std::string GetVolumeId() const;
    void SetVolumeId(const std::string &volumeId);

private:
    std::string m_volumeId;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif
