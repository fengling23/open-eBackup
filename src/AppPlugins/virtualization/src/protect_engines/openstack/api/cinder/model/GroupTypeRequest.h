/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GroupTypeRequest.h
 * @author
 * @brief 创建Group Type请求体定义
 * @version 0.1
 * @date 2023-2-8
 */
#ifndef CREATE_GROUP_TYPE_REQUEST_H
#define CREATE_GROUP_TYPE_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class GroupTypeRequest : public ModelBase {
public:
    GroupTypeRequest();
    virtual ~GroupTypeRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    GroupTypeRequestBodyMsg GetBody() const;
    bool BodyIsSet() const;
    void UnsetBody();
    void SetBody(const GroupTypeRequestBodyMsg& body);
    void SetGroupTypeId(const std::string &groupTypeId);
    std::string GetApiVersion() const;
    void SetApiVersion(const std::string apiVersion);
    std::string GetGroupTypeId() const;

protected:
    GroupTypeRequestBodyMsg m_body;
    bool m_bodyIsSet { false };
    std::string m_groupTypeId;
    std::string m_apiVersion;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif