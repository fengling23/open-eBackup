/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file DetachServerVolumeResponse.h
 * @author l00601328
 * @brief ECS云服务器卸载磁盘响应模型定义
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef HCS_DETACH_SERVER_VOLUME_RESPONSE_H
#define HCS_DETACH_SERVER_VOLUME_RESPONSE_H

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "protect_engines/hcs/common/HcsMacros.h"

using namespace VirtPlugin;

HCS_PLUGIN_NAMESPACE_BEGIN

class DetachServerVolumeResponse : public ResponseModel {
public:
    DetachServerVolumeResponse() {};
    ~DetachServerVolumeResponse() {};
};

HCS_PLUGIN_NAMESPACE_END

#endif