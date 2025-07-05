/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file AttachServerVolumeRequest.h
 * @author
 * @brief OpenStack挂载磁盘请求模型定义
 * @version 0.1
 * @date 2022-12-15
 */

#ifndef OPENSTACK_ATTACH_VOLUME_REQUEST_H
#define OPENSTACK_ATTACH_VOLUME_REQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "common/token_mgr/TokenDetail.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class AttachServerVolumeRequest : public VirtPlugin::ModelBase {
public:
    AttachServerVolumeRequest();
    ~AttachServerVolumeRequest();

    virtual VirtPlugin::Scope GetScopeType() const override;
    VirtPlugin::ApiType GetApiType() override;

    /// <summary>
    /// 云服务器ID。
    /// </summary>
    std::string GetServerId() const;
    bool ServerIdIsSet() const;
    void UnsetServerId();
    void SetServerId(const std::string &value);

    /// <summary>
    /// 云磁盘ID。
    /// </summary>
    std::string GetVolumeId() const;
    bool VolumeIdIsSet() const;
    void UnsetVolumeId();
    void SetVolumeId(const std::string &value);

    /// <summary>
    /// 磁盘挂载点。
    /// </summary>
    std::string GetDevice() const;
    bool DeviceIsSet() const;
    void UnsetDevice();
    void SetDevice(const std::string &value);

protected:
    std::string m_serverId;
    bool m_serverIdIsSet;
    std::string m_volumeId;
    bool m_volumeIdIsSet;
    std::string m_device;
    bool m_deviceIsSet;
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif
