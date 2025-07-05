/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotListResponse.cpp
 * @author
 * @brief 获取快照列表信息
 * @version 0.1
 * @date 2023-02-08
 */
#include "GetSnapshotListResponse.h"
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
GetSnapshotListResponse::GetSnapshotListResponse() {}
GetSnapshotListResponse::~GetSnapshotListResponse() {}
 
bool GetSnapshotListResponse::Serial()
{
    if (m_body.empty()) {
        ERRLOG("GetSnapshotListResponse body is empty.");
        return false;
    }
    if (!Module::JsonHelper::JsonStringToStruct(m_body, m_snapshotList)) {
        ERRLOG("Failed to trans data from json string to server list.");
        return false;
    }
    return true;
}
 
SnapshotDetialList GetSnapshotListResponse::GetSnapshotList() const
{
    return m_snapshotList;
}
 
OPENSTACK_PLUGIN_NAMESPACE_END
