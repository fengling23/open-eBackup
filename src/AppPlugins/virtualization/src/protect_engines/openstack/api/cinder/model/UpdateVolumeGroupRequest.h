/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file UpdateVolumeGroupRequest.h
 * @author
 * @brief 添加卷到Volume Group请求体定义
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef UPDATE_VOLUME_GROUP_REQUEST_H
#define UPDATE_VOLUME_GROUP_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class UpdateVolumeGroupRequest : public ModelBase {
public:
    UpdateVolumeGroupRequest();
    virtual ~UpdateVolumeGroupRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    UpdateGroupRequestBodyMsg GetBody() const;
    bool BodyIsSet() const;
    void UnsetBody();
    void SetBody(const UpdateGroupRequestBodyMsg& body);
    void SetGroupId(const std::string groupId);
    std::string GetGroupId() const;
    std::string GetApiVersion() const;
    void SetApiVersion(const std::string apiVersion);
    bool ApiVersionIsSet() const;

protected:
    UpdateGroupRequestBodyMsg m_body;
    std::string m_groupId;
    std::string m_apiVersion;
    bool m_apiVersionIsSet { false };
    bool m_bodyIsSet { false };
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif