/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateVolumeTypeRequest.h
 * @author
 * @brief 创建Group Type请求体定义
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef CREATE_VOLUME_TYPE_REQUEST_H
#define CREATE_VOLUME_TYPE_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "VolumeDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class CreateVolumeTypeRequest : public ModelBase {
public:
    CreateVolumeTypeRequest();
    virtual ~CreateVolumeTypeRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    VolumeTypeRequestBodyMsg GetBody() const;
    bool BodyIsSet() const;
    void UnsetBody();
    void SetBody(const VolumeTypeRequestBodyMsg& body);

protected:
    VolumeTypeRequestBodyMsg m_body;
    bool m_bodyIsSet { false };
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif