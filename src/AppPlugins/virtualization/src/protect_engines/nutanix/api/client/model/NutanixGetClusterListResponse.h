/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetClusterList.h
 * @author
 * @brief Nutanix获取虚拟机信息,请求消息类
 * @version 0.1
 * @date 2024-10-20
 */

#ifndef NUTANIX_GET_CLUSTER_LIST_RESPONSE_H
#define NUTANIX_GET_CLUSTER_LIST_RESPONSE_H

#include <string>
#include <vector>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "NutanixRequest.h"
#include "protect_engines/nutanix/common/NutanixStructs.h"

namespace NutanixPlugin {

struct ClusterListResponse {
    std::string uuid;
    std::string version;
    std::string name;
    std::string arch;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(uuid)
    SERIAL_MEMEBER(version)
    SERIAL_MEMEBER(name)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(arch, cluster_arch)
    END_SERIAL_MEMEBER
};

struct ClusterListDataResponse {
    std::vector< struct ClusterListResponse > entities;
    struct ClusterListMetadata metadata;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(entities)
    SERIAL_MEMEBER(metadata)
    END_SERIAL_MEMEBER
};

using namespace VirtPlugin;

class GetClusterListRequest : public NutanixRequest {
public:
    GetClusterListRequest(int32_t count, int32_t page) : m_count(count), m_page(page)
    {
        url = "PrismGateway/services/rest/v2.0/clusters";
    }
    ~GetClusterListRequest() = default;
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "GET";
        requestInfo.m_queryParams["length"] = std::to_string(m_count);
        requestInfo.m_queryParams["offset"] = std::to_string(m_page);
        requestInfo.m_body = "";
    }
private:
    int32_t m_count;                      // Number of Clusters to retrieve
    std::string m_filterCriteria;        // Filter criteria
    std::string m_sortCriteria;          // Sort criteria
    std::string m_searchString;          // Search string
    std::vector<std::string> m_searchAttributeList;               // Search attribute list
    int32_t m_page;                       // Page number, 从1开始,指第一页;
    std::string m_projection;             // Projections on the attributes
};

class GetClusterRequest : public NutanixRequest {
public:
    explicit GetClusterRequest(std::string clusterUUID) : m_clusterUUID(clusterUUID)
    {
        url = "PrismGateway/services/rest/v2.0/clusters/" + clusterUUID;
        if (clusterUUID.empty()) {
            ERRLOG("cluster uuid is emtpy.");
        }
    }
    ~GetClusterRequest() = default;
    void FillRequest(RequestInfo &requestInfo)
    {
        requestInfo.m_method = "GET";
        requestInfo.m_queryParams["id"] = m_clusterUUID;
    }

private:
    std::string m_clusterUUID;
};

};

#endif