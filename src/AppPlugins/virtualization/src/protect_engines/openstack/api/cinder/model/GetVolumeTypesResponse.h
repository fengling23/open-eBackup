 /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetVolumeTypesResponse.h
 * @brief 卷类型信息响应体定义
 * @version 0.1
 * @date 2023-8-21
 */
#ifndef GET_VOLUME_TYPES_RESPONSE_H
#define GET_VOLUME_TYPES_RESPONSE_H

#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "VolumeDetail.h"

using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class GetVolumeTypesResponse : public ResponseModel {
public:
    GetVolumeTypesResponse();
    virtual ~GetVolumeTypesResponse();
    bool Serial();
    VolumeTypeList GetVolumeTypes() const;

protected:
    VolumeTypeList m_volumeTypes;
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif
