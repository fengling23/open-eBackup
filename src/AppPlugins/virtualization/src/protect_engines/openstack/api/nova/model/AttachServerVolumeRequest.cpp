/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file AttachServerVolumeRequest.cpp
 * @author
 * @brief Openstack云服务器挂载磁盘请求模型定义
 * @version 0.1
 * @date 2022-07-25
 */

#include "AttachServerVolumeRequest.h"

using namespace VirtPlugin;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
AttachServerVolumeRequest::AttachServerVolumeRequest()
    : m_serverId(""), m_serverIdIsSet(false), m_volumeId(""), m_volumeIdIsSet(false), m_device(""), m_deviceIsSet(false)
{}

AttachServerVolumeRequest::~AttachServerVolumeRequest() = default;

Scope AttachServerVolumeRequest::GetScopeType() const
{
    return Scope::ADMIN_PROJECT;
}

ApiType AttachServerVolumeRequest::GetApiType()
{
    return ApiType::NOVA;
}

std::string AttachServerVolumeRequest::GetServerId() const
{
    return m_serverId;
}

void AttachServerVolumeRequest::SetServerId(const std::string &value)
{
    m_serverId = value;
    m_serverIdIsSet = true;
}

bool AttachServerVolumeRequest::ServerIdIsSet() const
{
    return m_serverIdIsSet;
}

void AttachServerVolumeRequest::UnsetServerId()
{
    m_volumeIdIsSet = false;
}

std::string AttachServerVolumeRequest::GetVolumeId() const
{
    return m_volumeId;
}

void AttachServerVolumeRequest::SetVolumeId(const std::string &value)
{
    m_volumeId = value;
    m_volumeIdIsSet = true;
}

bool AttachServerVolumeRequest::VolumeIdIsSet() const
{
    return m_volumeIdIsSet;
}

void AttachServerVolumeRequest::UnsetVolumeId()
{
    m_volumeIdIsSet = false;
}

std::string AttachServerVolumeRequest::GetDevice() const
{
    return m_device;
}

void AttachServerVolumeRequest::SetDevice(const std::string &value)
{
    m_device = value;
    m_deviceIsSet = true;
}

bool AttachServerVolumeRequest::DeviceIsSet() const
{
    return m_deviceIsSet;
}

void AttachServerVolumeRequest::UnsetDevice()
{
    m_deviceIsSet = false;
}
OPENSTACK_PLUGIN_NAMESPACE_END