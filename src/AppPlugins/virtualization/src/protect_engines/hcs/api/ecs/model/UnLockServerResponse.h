/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file UnLockServerResponse.h
 * @author l00601328
 * @brief ECS解锁云服务器响应模型定义
 * @version 0.1
 * @date 2022-06-7-8
 */
#ifndef HCS_UN_LOCK_SERVER_RESPONSE_H
#define HCS_UN_LOCK_SERVER_RESPONSE_H

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "protect_engines/hcs/common/HcsMacros.h"

using namespace VirtPlugin;

HCS_PLUGIN_NAMESPACE_BEGIN

class UnLockServerResponse : public ResponseModel {
public:
    UnLockServerResponse() {};
    ~UnLockServerResponse() {};
};

HCS_PLUGIN_NAMESPACE_END

#endif