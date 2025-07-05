/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief Nutanix删除虚拟机,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef NUTANIX_DEL_VM_REQ_H
#define NUTANIX_DEL_VM_REQ_H
 
#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "common/Structs.h"
#include "NutanixRequest.h"

namespace NutanixPlugin {

class DeleteVmRequest : public NutanixRequest {
public:
    explicit DeleteVmRequest(std::string vmId):m_vmId(vmId)
    {
        url = "PrismGateway/services/rest/v2.0/vms/{vmId}";
    }
    ~DeleteVmRequest() = default;

    std::string GetVmId()
    {
        return m_vmId;
    }
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "DELETE";
        requestInfo.m_pathParams["vmId"]= m_vmId;
        requestInfo.m_body = "";
    }

private:
    std::string m_vmId;
};
};
#endif