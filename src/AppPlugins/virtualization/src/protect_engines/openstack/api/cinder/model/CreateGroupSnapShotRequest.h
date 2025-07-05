/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateGroupSnapShotRequest.h
 * @author
 * @brief 创建卷组快照请求体定义
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef CREATE_GROUP_SNAPSHOT_REQUEST_H
#define CREATE_GROUP_SNAPSHOT_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class CreateGroupSnapShotRequest : public ModelBase {
public:
    CreateGroupSnapShotRequest();
    virtual ~CreateGroupSnapShotRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    GroupSnapShotRequestBodyMsg GetBody() const;
    bool BodyIsSet() const;
    void UnsetBody();
    void SetBody(const GroupSnapShotRequestBodyMsg& body);
    std::string GetApiVersion() const;
    void SetApiVersion(const std::string apiVersion);
    bool ApiVersionIsSet() const;

protected:
    GroupSnapShotRequestBodyMsg m_body;
    std::string m_apiVersion;
    bool m_apiVersionIsSet { false };
    bool m_bodyIsSet { false };
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif