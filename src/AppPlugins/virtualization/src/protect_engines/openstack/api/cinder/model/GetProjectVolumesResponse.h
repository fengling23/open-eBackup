/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetProjectVolumesResponse.h
 * @author x00515795
 * @brief 获取项目下所有的云主机
 * @version 0.1
 * @date 2022-12-15
 */
#ifndef GET_PROJECT_VOLUMES_RESPONSE_H
#define GET_PROJECT_VOLUMES_RESPONSE_H

#include <string>
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/api/cinder/model/VolumeDetail.h"
using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetProjectVolumesResponse : public ResponseModel {
public:
    GetProjectVolumesResponse();
    ~GetProjectVolumesResponse();

    bool Serial();
    VolumeList GetProjectVolumes();

protected:
    VolumeList m_volumeList;
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif