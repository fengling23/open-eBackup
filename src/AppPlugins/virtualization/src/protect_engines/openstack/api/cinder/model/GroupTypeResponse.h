/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GroupTypeResponse.h
 * @author
 * @brief GroupTypeResponse
 * @version 0.1
 * @date 2023-2-8
 */
#ifndef OPENSTACK_CREATE_GROUPTYPE_RESPONSE_H
#define OPENSTACK_CREATE_GROUPTYPE_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "GroupDetails.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GroupTypeResponse : public ResponseModel {
public:
    GroupTypeResponse();
    ~GroupTypeResponse();
    bool Serial();
    const GroupTypeResponseBodyMsg& GetGroupTypeBody() const;
    std::string GetGroupTypeId() const;
 
protected:
    GroupTypeResponseBodyMsg m_groupTypeBody;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif // OPENSTACK_CREATE_GROUPTYPE_RESPONSE_H