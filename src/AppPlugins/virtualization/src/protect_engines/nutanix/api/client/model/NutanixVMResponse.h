/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetClusterList.h
 * @author
 * @brief Nutanix获取虚拟机信息,请求消息类
 * @version 0.1
 * @date 2024-10-20
 */

#ifndef NUTANIX_VM_LIST_RESPONSE_H
#define NUTANIX_VM_LIST_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "common/Structs.h"
#include "NutanixRequest.h"
#include "protect_engines/nutanix/common/NutanixStructs.h"

namespace NutanixPlugin {
    struct SetVMPowerStateBody {
        // ['ON', 'OFF', 'POWERCYCLE', 'RESET', 'PAUSE', 'SUSPEND', 'RESUME', 'SAVE', 'ACPI_SHUTDOWN', 'ACPI_REBOOT']
        std::string transition;
        std::string uuid;

        BEGIN_SERIAL_MEMEBER
        SERIAL_MEMEBER(transition)
        SERIAL_MEMEBER(uuid)
        END_SERIAL_MEMEBER
    };

using namespace VirtPlugin;

class PowerOffVmRequest : public NutanixRequest {
public:
    explicit PowerOffVmRequest(const std::string &vmUuid) : m_vmUuid(vmUuid)
    {
        if (vmUuid.empty()) {
            ERRLOG("VM uuid is empty.");
        }
        url = "PrismGateway/services/rest/v2.0/vms/" + vmUuid + "/set_power_state";
        m_powerState.transition = "OFF";
        m_powerState.uuid = vmUuid;
    }

    ~PowerOffVmRequest() = default;
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "POST";
        Module::JsonHelper::StructToJsonString(m_powerState, requestInfo.m_body);
    }
private:
    std::string m_vmUuid;
    SetVMPowerStateBody m_powerState;
};

class PowerOnVmRequest : public NutanixRequest {
public:
    PowerOnVmRequest(const std::string &vmUuid) : m_vmUuid(vmUuid)
    {
        if (vmUuid.empty()) {
            ERRLOG("VM uuid is empty.");
        }
        url = "PrismGateway/services/rest/v2.0/vms/" + vmUuid + "/set_power_state";
        m_powerState.transition = "ON";
        m_powerState.uuid = vmUuid;
    }

    ~PowerOnVmRequest() = default;
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "POST";
        Module::JsonHelper::StructToJsonString(m_powerState, requestInfo.m_body);
    }
private:
    std::string m_vmUuid;
    SetVMPowerStateBody m_powerState;
};

};

#endif