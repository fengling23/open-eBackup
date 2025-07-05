/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetDomainsResponse.h
 * @author
 * @brief  查询云平台所有Domain返回值
 * @version 0.1
 * @date 2023-3-14
 */
#ifndef KEYSTONE_GET_DOMAINS_RESPONSE_H
#define KEYSTONE_GET_DOMAINS_RESPONSE_H

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/common/Structs.h"
using VirtPlugin::ResponseModel;


OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class GetDomainsResponse : public ResponseModel {
public:
    GetDomainsResponse();
    ~GetDomainsResponse();

    bool Serial();
    DomainInfo GetDomainList();

protected:
    DomainInfo m_domains;
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif