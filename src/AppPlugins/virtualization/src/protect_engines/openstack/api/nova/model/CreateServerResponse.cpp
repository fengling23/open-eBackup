/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateServerResponse.cpp
 * @author
 * @brief Nova创建虚拟机响应模型定义
 * @version 0.1
 * @date 2023-08-23
 */
#include "CreateServerResponse.h"
#include <common/JsonHelper.h>
#include "log/Log.h"

using namespace VirtPlugin;

namespace {
const std::string MODULE_NAME = "CreateServerResponse";
}
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
CreateServerResponse::CreateServerResponse() {}
 
CreateServerResponse::~CreateServerResponse() {}
 
bool CreateServerResponse::Serial()
{
    if (m_body.empty()) {
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_serverDetail)) {
        ERRLOG("Failed to trans data from json string to struct.");
        return false;
    }
    return true;
}

ServerDetail CreateServerResponse::GetServerDetail() const
{
    return m_serverDetail;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END