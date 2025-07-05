# /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateVolumeTypeRequest.cpp
 * @author
 * @brief 创建Group Type请求体定义
 * @version 0.1
 * @date 2022-10-25
 */
#include "CreateVolumeTypeRequest.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

CreateVolumeTypeRequest::CreateVolumeTypeRequest() {}

CreateVolumeTypeRequest::~CreateVolumeTypeRequest() {}

Scope CreateVolumeTypeRequest::GetScopeType() const
{
    return Scope::PROJECT;
}

ApiType CreateVolumeTypeRequest::GetApiType()
{
    return ApiType::CINDER;
}

VolumeTypeRequestBodyMsg CreateVolumeTypeRequest::GetBody() const
{
    return m_body;
}

bool CreateVolumeTypeRequest::BodyIsSet() const
{
    return m_bodyIsSet;
}

void CreateVolumeTypeRequest::UnsetBody()
{
    m_bodyIsSet = false;
}

void CreateVolumeTypeRequest::SetBody(const VolumeTypeRequestBodyMsg& body)
{
    m_body = body;
    m_bodyIsSet = true;
}

OPENSTACK_PLUGIN_NAMESPACE_END
