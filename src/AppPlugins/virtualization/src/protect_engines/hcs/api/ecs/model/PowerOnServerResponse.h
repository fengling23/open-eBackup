/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file PowerOnServerResponse.h
 * @author l00601328
 * @brief ECS开启云服务器响应模型定义
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef HCS_POWER_ON_SERVER_RESPONSE_H
#define HCS_POWER_ON_SERVER_RESPONSE_H

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "protect_engines/hcs/common/HcsMacros.h"

using namespace VirtPlugin;

HCS_PLUGIN_NAMESPACE_BEGIN

class PowerOnServerResponse : public ResponseModel {
public:
    PowerOnServerResponse() {};
    ~PowerOnServerResponse() {};
};

HCS_PLUGIN_NAMESPACE_END

#endif