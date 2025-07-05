/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * @Date: 2022-12-10 10:47:29
 * @LastEditTime: 2022-12-10 10:56:02
 * @LastEditors: Please set LastEditors
 * @Description: In User Settings Edit
 * @FilePath: \master_backup_software_1.3.0_1207\plugins\virtualization\src\common\token_mgr\GetTokenResponse.cpp
 */
#include "GetTokenResponse.h"
#include <common/JsonHelper.h>
#include "log/Log.h"


namespace {
const std::string MODULE_NAME = "GetTokenResponse";
}

VIRT_PLUGIN_NAMESPACE_BEGIN

GetTokenResponse::GetTokenResponse() {}

GetTokenResponse::~GetTokenResponse() {}

bool GetTokenResponse::Serial()
{
    if (m_body.empty()) {
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_tokenDetail)) {
        ERRLOG("Failed to trans data from json string to struct.");
        return false;
    }
    return true;
}

TokenDetail GetTokenResponse::GetTokenDetail() const
{
    return m_tokenDetail;
}

VIRT_PLUGIN_NAMESPACE_END