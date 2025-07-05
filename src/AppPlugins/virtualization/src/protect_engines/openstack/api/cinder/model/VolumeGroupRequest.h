/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file VolumeGroupRequest.h
 * @author
 * @brief 创建Volume Group请求体定义
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef CREATE_VOLUME_GROUP_REQUEST_H
#define CREATE_VOLUME_GROUP_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class VolumeGroupRequest : public ModelBase {
public:
    VolumeGroupRequest();
    virtual ~VolumeGroupRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    VolumeGroupRequestBodyMsg GetBody() const;
    bool BodyIsSet() const;
    void UnsetBody();
    void SetBody(const VolumeGroupRequestBodyMsg& body);
    void SetApiVersion(const std::string apiVersion);
    std::string GetApiVersion() const;
    bool ApiVersionIsSet() const;
    void SetGroupId(const std::string groupId);
    std::string GetGroupId() const;

protected:
    VolumeGroupRequestBodyMsg m_body;
    std::string m_apiVersion;
    bool m_bodyIsSet { false };
    bool m_apiVersionIsSet { false };
    std::string m_groupId;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif