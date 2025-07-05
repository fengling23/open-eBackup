/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ActiveSnapConsistencyResponse.h
 * @author
 * @brief ActiveSnapConsistencyResponse
 * @version 0.1
 * @date 2022-10-25
 */
#ifndef ACTIVE_SNAPSHOT_CONSISTENCY_RESPONSE_H
#define ACTIVE_SNAPSHOT_CONSISTENCY_RESPONSE_H

#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
class ActiveSnapConsistencyResponse : public ResponseModel {
public:
    ActiveSnapConsistencyResponse() {}
    virtual ~ActiveSnapConsistencyResponse() {}
};
OPENSTACK_PLUGIN_NAMESPACE_END

#endif