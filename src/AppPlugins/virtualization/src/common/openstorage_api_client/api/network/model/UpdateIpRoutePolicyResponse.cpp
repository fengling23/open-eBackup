/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file UpdateIpRoutePolicyResponse.cpp
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-03-08
 */

#include "UpdateIpRoutePolicyResponse.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

int64_t UpdateIpRoutePolicyResponse::GetErrorCode()
{
    return m_rspMsg.error.code;
}

bool UpdateIpRoutePolicyResponse::Serial()
{
    if (m_body.empty()) {
        return false;
    }
    DBGLOG("Get ip rule policy response: %s", WIPE_SENSITIVE(m_body).c_str());
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_rspMsg)) {
        ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
        return false;
    }

    return true;
}

VIRT_PLUGIN_NAMESPACE_END