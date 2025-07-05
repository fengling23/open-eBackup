/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskRes.h
 * @author
 * @brief CNware创建快照,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef NUTANIX_GET_STORAGECONTAINER_RES_H
#define NUTANIX_GET_STORAGECONTAINER_RES_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "common/Structs.h"
#include "NutanixRequest.h"

namespace NutanixPlugin {

class GetStorageContainerRequest : public NutanixRequest {
public:
    explicit GetStorageContainerRequest(std::string storagecontainerId):m_storagecontainerId(storagecontainerId)
    {
        url = "PrismGateway/services/rest/v2.0/storage_containers/{storagecontainerId}";
    }
    ~GetStorageContainerRequest() = default;
    
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "GET";
        requestInfo.m_pathParams["storagecontainerId"]= m_storagecontainerId;
        requestInfo.m_body = "";
    }
 
    std::string GetStorageContainerId()
    {
        return m_storagecontainerId;
    }
 
private:
    std::string m_storagecontainerId;
};

struct NutanixStorageContainerInfo {
    std::string clusterId;
    std::string containerId;
    std::string name;
    bool markRemoval;
    int32_t maxCapacity;
    ContainerUserStats usageStats;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(clusterId, cluster_uuid)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(containerId, storage_container_uuid)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(name, name)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(markRemoval, mark_for_removal)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(maxCapacity, max_capacity)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(usageStats, usage_stats)
    END_SERIAL_MEMEBER
};

};

#endif