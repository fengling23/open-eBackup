/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateSnapshotResponse.cpp
 * @author
 * @brief CreateSnapshotResponse
 * @version 0.1
 * @date 2022-7-11
 */
#include "CreateSnapshotResponse.h"
#include <common/JsonHelper.h>

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

CreateSnapshotResponse::CreateSnapshotResponse() {}

CreateSnapshotResponse::~CreateSnapshotResponse() {}

bool CreateSnapshotResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("CreateSnapshotResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_snapshot)) {
        ERRLOG("Failed to trans data from json string to snapshot.");
        return false;
    }
    return true;
}

const SnapshotDetailsMsg &CreateSnapshotResponse::GetSnapshotDetails() const
{
    return m_snapshot;
}

OPENSTACK_PLUGIN_NAMESPACE_END
