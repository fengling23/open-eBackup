/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskRes.h
 * @author
 * @brief CNware创建快照,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef NUTANIX_GET_SNAPSHOT_RES_H
#define NUTANIX_GET_SNAPSHOT_RES_H

#include <string>
#include <common/JsonHelper.h>
#include "common/Structs.h"
#include "NutanixRequest.h"
#include "protect_engines/nutanix/common/NutanixStructs.h"

namespace NutanixPlugin {

class GetSnapshotRequest : public NutanixRequest {
public:
    explicit GetSnapshotRequest(std::string snapshotId):m_snapshotId(snapshotId)
    {
        url = "PrismGateway/services/rest/v2.0/snapshots/{snapshotId}";
    }
    ~GetSnapshotRequest() = default;
    
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "GET";
        requestInfo.m_pathParams["snapshotId"]= m_snapshotId;
        requestInfo.m_body = "";
    }
 
private:
    std::string m_snapshotId;
};

struct NutanixSnapshotInfo {
    bool isDeleted;
    std::string groupId;
    std::string logicalTimestamp;
    std::string name;
    std::string id;
    std::string vmId;
    NutanixVMInfo oringeVm;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(isDeleted, deleted)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(groupId, group_uuid)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(logicalTimestamp, logical_timestamp)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(name, snapshot_name)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(id, uuid)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(vmId, vm_uuid)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(oringeVm, vm_create_spec)
    END_SERIAL_MEMEBER
};
};
#endif