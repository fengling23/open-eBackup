/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file UpdateIpRoutePolicyResponse.h
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-03-08
 */

#ifndef __UPDATE_IPROUTE_POLICY_RESPONSE__
#define __UPDATE_IPROUTE_POLICY_RESPONSE__

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

/*
 * Response body: {"error":{"code":0}}
 */
struct ErrorInfo {
    int64_t code;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(code)
    END_SERIAL_MEMEBER
};

struct ResponseMsg {
    ErrorInfo error;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(error)
    END_SERIAL_MEMEBER
};

class UpdateIpRoutePolicyResponse : public VirtPlugin::ResponseModel {
public:
    UpdateIpRoutePolicyResponse() = default;
    ~UpdateIpRoutePolicyResponse() = default;

    int64_t GetErrorCode();
    bool Serial();

protected:
    ResponseMsg m_rspMsg;
};

VIRT_PLUGIN_NAMESPACE_END

#endif // __UPDATE_IPROUTE_POLICY_RESPONSE__