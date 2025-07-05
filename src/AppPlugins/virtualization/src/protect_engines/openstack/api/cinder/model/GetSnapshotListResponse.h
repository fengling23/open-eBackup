 /*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetSnapshotListResponse.h
 * @author
 * @brief 快照信息响应体定义
 * @version 0.1
 * @date 2023-02-08
 */
#ifndef GET_SNAPSHOT_LIST_RESPONSE_H
#define GET_SNAPSHOT_LIST_RESPONSE_H
 
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "SnapshotDetails.h"
 
using VirtPlugin::ResponseModel;
 
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetSnapshotListResponse : public ResponseModel {
public:
    GetSnapshotListResponse();
    virtual ~GetSnapshotListResponse();
    bool Serial();
    SnapshotDetialList GetSnapshotList() const;
 
protected:
    SnapshotDetialList  m_snapshotList;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif
