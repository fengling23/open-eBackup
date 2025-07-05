/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file VolumeResponse.h
 * @author h00668904
 * @brief 卷的增(add)删(delete)改(update)查(query)
 * @version 0.1
 * @date 2022-12-19
 */
#ifndef VOLUME_RESPONSE_H
#define VOLUME_RESPONSE_H

#include <string>
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/api/cinder/model/VolumeDetail.h"
using VirtPlugin::ResponseModel;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class VolumeResponse : public ResponseModel {
public:
    VolumeResponse();
    ~VolumeResponse();

    bool Serial();
    // add, query use
    Volume GetVolume();

protected:
    Volume m_volume;
};

OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif