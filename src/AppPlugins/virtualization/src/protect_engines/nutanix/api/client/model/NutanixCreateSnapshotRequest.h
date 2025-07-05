/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief Nutanix给需要备份的虚拟机打快照,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef NUTANIX_CREATE_NUSNAPSHOT_REQ_H
#define NUTANIX_CREATE_NUSNAPSHOT_REQ_H
 
#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "common/Structs.h"
#include "NutanixRequest.h"

namespace NutanixPlugin {

struct SnapshotSpec {
    std::string uuid;
    std::string vmUuid;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(uuid, uuid)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(vmUuid, vm_uuid)
    END_SERIAL_MEMEBER
};

struct CreateSnapshotInfo {
    std::vector<SnapshotSpec> snapshotSpec;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(snapshotSpec, snapshot_specs)
    END_SERIAL_MEMEBER
};

class NutanixCreateSnapshotRequest : public NutanixRequest {
public:
    NutanixCreateSnapshotRequest(std::string snapshotId, std::string vmId)
    {
        SnapshotSpec tmp;
        tmp.uuid = snapshotId;
        tmp.vmUuid = vmId;
        m_snapshotCreate.snapshotSpec.push_back(tmp);
        url = "PrismGateway/services/rest/v2.0/snapshots";
    }
    ~NutanixCreateSnapshotRequest() = default;

    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "POST";
        if (! Module::JsonHelper::StructToJsonString(m_snapshotCreate, requestInfo.m_body)) {
            ERRLOG("Convert CreateSnapshotInfo failed.");
            return;
        }
    }

private:
    CreateSnapshotInfo m_snapshotCreate;
};
};
 
#endif