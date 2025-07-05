/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainProjectsResponse.h
 * @author
 * @brief  查询Domain下所有projects响应体
 * @version 0.1
 * @date 2022-12-12
 */
#ifndef KEYSTONE_GET_PROJECTS_RESPONSE_H
#define KEYSTONE_GET_PROJECTS_RESPONSE_H

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/common/Structs.h"
using VirtPlugin::ResponseModel;


OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetDomainProjectsResponse : public ResponseModel {
public:
    GetDomainProjectsResponse();
    ~GetDomainProjectsResponse();

    bool Serial();
    ProjectList GetProjectList();

protected:
    ProjectList m_projects;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif