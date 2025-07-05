/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ActiveSnapConsistencyRequest.h
 * @author
 * @brief ActiveSnapConsistencyRequest
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef ACTIVE_SNAPSHOT_CONSISTENCY_REQUEST_H
#define ACTIVE_SNAPSHOT_CONSISTENCY_REQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class ActiveSnapConsistencyRequest : public ModelBase {
public:
    ActiveSnapConsistencyRequest();
    virtual ~ActiveSnapConsistencyRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    void SetVolUUID(const std::string &uuid);
    std::string GetVolUUID();
    void SetSnapProviderLocationList(const std::vector<std::string> &snapProvicerLocation);
    std::vector<std::string> GetSnapProviderLocationList();

protected:
    std::string m_volUUID;
    std::vector<std::string> m_snapProviderLocationList;
};
OPENSTACK_PLUGIN_NAMESPACE_END
#endif