/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetWMInfoResponse.h
 * @author
 * @brief Nutanix获取虚拟机信息,返回数据子类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef NUTANIX_GET_VM_INFO_RESPONSE_H
#define NUTANIX_GET_VM_INFO_RESPONSE_H

#include <string>
#include <vector>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "common/Structs.h"
#include "NutanixRequest.h"
#include "protect_engines/nutanix/common/NutanixStructs.h"

namespace NutanixPlugin {
class GetVMInfoRequest : public NutanixRequest {
public:
    explicit GetVMInfoRequest(std::string vmId) : m_vmId(vmId), m_includeVmDiskConfig(true), m_includeVmNicConfig(true)
    {
        url = "PrismGateway/services/rest/v2.0/vms/{vmId}";
    }
    ~GetVMInfoRequest() = default;

    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "GET";
        requestInfo.m_pathParams["vmId"] = m_vmId;
        requestInfo.m_queryParams["include_vm_disk_config"] = m_includeVmDiskConfig ? "True" : "False";
        requestInfo.m_queryParams["include_vm_nic_config"] = m_includeVmNicConfig ? "True" : "False";
        requestInfo.m_body = "";
    }

    void SetVmDiskConfig(bool includeVmDiskConfig)
    {
        m_includeVmDiskConfig = includeVmDiskConfig;
    }

    void SetVmNicConfig(bool includeVmNicConfig)
    {
        m_includeVmNicConfig = includeVmNicConfig;
    }

    std::string GetVmId()
    {
        return m_vmId;
    }

private:
    std::string m_vmId;
    bool m_includeVmDiskConfig;    // Whether to include Virtual Machine disk information.
    bool m_includeVmNicConfig;     // Whether to include network information.
};
};

#endif