/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetVolumeTypesRequest.h
 * @author l30048621
 * @brief 获取项目下卷类型
 * @version 0.1
 * @date 2023-8-21
 */
#ifndef GET_VOLUME_TYPES_REQUEST_H
#define GET_VOLUME_TYPES_REQUEST_H
 
#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class GetVolumeTypesRequest : public ModelBase {
public:
    GetVolumeTypesRequest();
    ~GetVolumeTypesRequest();
 
    virtual Scope GetScopeType() const override;
    ApiType GetApiType() override;
    void SetVolumeTypeName(const std::string &volumeTypeName);
    std::string GetVolumeTypeName() const;

protected:
    std::string m_apiVersion;
    std::string m_VolumeTypeName = "";
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif