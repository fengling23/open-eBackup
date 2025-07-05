/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ServerRequest.h
 * @author h00668904
 * @brief server相关，通用的请求
 * @version 0.1
 * @date 2022-12-28
 */
#ifndef OPENSTACK_SERVER_REQUEST_H
#define OPENSTACK_SERVER_REQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "common/token_mgr/TokenDetail.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class ServerRequest : public VirtPlugin::ModelBase {
public:
    ServerRequest() {}
    ~ServerRequest() {}

    virtual VirtPlugin::Scope GetScopeType() const override
    {
        return VirtPlugin::Scope::PROJECT;
    }
    virtual VirtPlugin::ApiType GetApiType() override
    {
        return VirtPlugin::ApiType::NOVA;
    }

    std::string GetServerId() const
    {
        return m_serverId;
    }
    bool IsServerIdSet() const
    {
        return m_isServerIdSet;
    }
    void UnsetServerId()
    {
        m_isServerIdSet = false;
    }
    void SetServerId(const std::string& id)
    {
        m_serverId = id;
        m_isServerIdSet = true;
    }

protected:
    std::string m_serverId;
    bool m_isServerIdSet {false};
};

class DetachVolumeRequest : public ServerRequest {
public:
    DetachVolumeRequest() {}
    ~DetachVolumeRequest() {}
    virtual VirtPlugin::Scope GetScopeType() const override
    {
        return VirtPlugin::Scope::ADMIN_PROJECT;
    }
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif