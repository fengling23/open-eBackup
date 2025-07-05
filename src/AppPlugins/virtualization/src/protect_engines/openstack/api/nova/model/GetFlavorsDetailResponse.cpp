/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetFlavorsDetailResponse.cpp
 * @author
 * @brief Nova获取虚拟机类型详情响应模型定义
 * @version 0.1
 * @date 2023-8-24
 */
#include "GetFlavorsDetailResponse.h"
#include <common/JsonHelper.h>
#include "log/Log.h"

using namespace VirtPlugin;

namespace {
const std::string MODULE_NAME = "GetFlavorsDetailResponse";
}
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
GetFlavorsDetailResponse::GetFlavorsDetailResponse() {}
 
GetFlavorsDetailResponse::~GetFlavorsDetailResponse() {}
 
bool GetFlavorsDetailResponse::Serial()
{
    if (m_body.empty()) {
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_flavors)) {
        ERRLOG("Failed to trans data from json string to struct.");
        return false;
    }
    return true;
}

ServerFlavorList GetFlavorsDetailResponse::GetFlavorsDetail() const
{
    return m_flavors;
}

OPENSTACK_PLUGIN_NAMESPACE_END