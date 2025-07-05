/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServicesResponse.cpp
 * @author
 * @brief  查询所有services
 * @version 0.1
 * @date 2022-02-01
 */
#include "GetServicesResponse.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

GetServicesResponse::GetServicesResponse() {}

GetServicesResponse::~GetServicesResponse() {}

bool GetServicesResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("Get domain project response is empty.");
        return false;
    }

    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_services)) {
        ERRLOG("Convert response body to projects failed.");
        return false;
    }
    return true;
}

Services GetServicesResponse::GetServices()
{
    return m_services;
}

OPENSTACK_PLUGIN_NAMESPACE_END