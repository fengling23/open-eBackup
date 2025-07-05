 /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file UpdateVolumeBootableRequest.h
 * @author
 * @brief 更改卷可启动字段请求体定义
 * @version 0.1
 * @date 2023-8-22
 */
#ifndef UPDATE_VOLUME_BOOTABLE_REQUEST_H
#define UPDATE_VOLUME_BOOTABLE_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class UpdateVolumeBootableRequest : public ModelBase {
public:
    UpdateVolumeBootableRequest();
    virtual ~UpdateVolumeBootableRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    void SetVolumeId(const std::string& value);
    std::string GetVolumeId() const;
    bool VolumeIdIsSet() const;
    void UnsetVolumeId();

protected:
    std::string m_volumeId; // 卷ID。
    bool m_volumeIdIsSet;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif