/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief Nutanix给需要备份的虚拟机打快照,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef NUTANIX_DETACH_DISK_REQ_H
#define NUTANIX_DETACH_DISK_REQ_H
 
#include <string>
#include <vector>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "common/Structs.h"
#include "NutanixRequest.h"
#include "protect_engines/nutanix/common/NutanixStructs.h"

namespace NutanixPlugin {

struct DetachDiskAddress {
    std::string detachDiskId;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(detachDiskId, vmdisk_uuid)
    END_SERIAL_MEMEBER
};

struct DetachDiskInfo {
    DetachDiskAddress detachDisk;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(detachDisk, disk_address)
    END_SERIAL_MEMEBER
};
struct DetachDisksInfo {
    std::vector<DetachDiskInfo> vmDisks;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(vmDisks, vm_disks)
    END_SERIAL_MEMEBER
};

class DetachDiskRequest : public NutanixRequest {
public:
    explicit DetachDiskRequest(std::string vmId, std::string detachId): m_vmId(vmId)
    {
        DetachDiskInfo detachDiskInfo;
        detachDiskInfo.detachDisk.detachDiskId = detachId;
        m_detachDisk.vmDisks.push_back(detachDiskInfo);
        url = "PrismGateway/services/rest/v2.0/vms/{vmId}/disks/detach";
    }

    DetachDiskRequest(std::string vmId, const std::vector<std::string> &detachIds)
    {
        m_vmId = vmId;
        for (const auto &detachId : detachIds) {
            DetachDiskInfo detachDiskInfo;
            detachDiskInfo.detachDisk.detachDiskId = detachId;
            m_detachDisk.vmDisks.push_back(detachDiskInfo);
        }
        url = "PrismGateway/services/rest/v2.0/vms/{vmId}/disks/detach";
    }
    ~DetachDiskRequest() = default;

    std::string GetVmId()
    {
        return m_vmId;
    }
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "POST";
        requestInfo.m_pathParams["vmId"]= m_vmId;
        if (! Module::JsonHelper::StructToJsonString(m_detachDisk, requestInfo.m_body)) {
            ERRLOG("Convert AttachDiskInfo failed.");
            return;
        }
    }

private:
    DetachDisksInfo m_detachDisk;
    std::string m_vmId;
};
};
 
#endif