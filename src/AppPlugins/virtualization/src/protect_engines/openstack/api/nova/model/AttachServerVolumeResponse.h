/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file AttachServerVolumeResponse.h
 * @author
 * @brief OpenStack挂载磁盘响应模型定义
 * @version 0.1
 * @date 2022-12-15
 */

#ifndef OPENSTACK_ATTACH_VOLUME_RESPONE_H
#define OPENSTACK_ATTACH_VOLUME_RESPONE_H

#include <string>
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/api/nova/model/ServerDetail.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class AttachServerVolumeResponse : public VirtPlugin::ResponseModel {
public:
    AttachServerVolumeResponse();
    ~AttachServerVolumeResponse();
 
    bool Serial();
    AttachVolumeDetail GetServerAttachVolume();
 
private:
    AttachVolumeDetail m_volume;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif
