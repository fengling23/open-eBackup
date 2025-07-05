/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief Nutanix删除虚拟机快照,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef NUTANIX_DEL_NUSNAPSHOT_REQ_H
#define NUTANIX_DEL_NUSNAPSHOT_REQ_H
 
#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "common/Structs.h"
#include "NutanixRequest.h"

namespace NutanixPlugin {

class DelSnapshotRequest : public NutanixRequest {
public:
    explicit DelSnapshotRequest(std::string snapshotId):m_snapshotId(snapshotId)
    {
        url = "PrismGateway/services/rest/v2.0/snapshots/{snapshotId}";
    }
    ~DelSnapshotRequest() = default;

    std::string GetSnapshotId()
    {
        return m_snapshotId;
    }
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "DELETE";
        requestInfo.m_pathParams["snapshotId"]= m_snapshotId;
        requestInfo.m_body = "";
    }

private:
    std::string m_snapshotId;
};
};
#endif