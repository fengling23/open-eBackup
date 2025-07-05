/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file DeleteVolumeGroupRequest.h
 * @author
 * @brief 创建Volume Group请求体定义
 * @version 0.1
 * @date 2023-2-3
 */
#ifndef DELETE_VOLUME_GROUP_REQUEST_H
#define DELETE_VOLUME_GROUP_REQUEST_H
 
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class DeleteVolumeGroupRequest : public ModelBase {
public:
    DeleteVolumeGroupRequest();
    virtual ~DeleteVolumeGroupRequest();
 
    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;
 
    DeleteVolumeGroupRequestBodyMsg GetBody() const;
    void SetBody(const DeleteVolumeGroupRequestBodyMsg& body);
    void SetApiVersion(const std::string apiVersion);
    std::string GetApiVersion() const;
    void SetGroupId(const std::string& groupId);
    std::string GetGroupId();
 
protected:
    DeleteVolumeGroupRequestBodyMsg m_body;
    std::string m_apiVersion;
    std::string m_groupId;
};
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif