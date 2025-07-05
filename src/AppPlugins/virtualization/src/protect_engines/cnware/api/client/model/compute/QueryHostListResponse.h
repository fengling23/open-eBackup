/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file QueryHostListRequest.h
 * @author
 * @brief
 * @version 0.1
 * @date 2024-03-22
 */
#ifndef __QUERY_HOSTLIST_RESPONSE__
#define __QUERY_HOSTLIST_RESPONSE__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct HostRsp {
    std::string clusterId;
    std::string clusterName;
    std::string id;
    std::string ip;
    std::string cpuArchitecture; /* 主机CPU架构: x86_64 aarch64 mips64el sw_64 loongarch64 */
    std::string hostname;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(clusterId)
    SERIAL_MEMEBER(clusterName)
    SERIAL_MEMEBER(id)
    SERIAL_MEMEBER(ip)
    SERIAL_MEMEBER(cpuArchitecture)
    SERIAL_MEMEBER(hostname)
    END_SERIAL_MEMEBER
};

struct HostDataResponse {
    std::vector<HostRsp> data;
    std::string order;
    int32_t size;
    std::string sort;
    int32_t start;
    int64_t total;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(data)
    SERIAL_MEMEBER(order)
    SERIAL_MEMEBER(size)
    SERIAL_MEMEBER(sort)
    SERIAL_MEMEBER(start)
    SERIAL_MEMEBER(total)
    END_SERIAL_MEMEBER
};

class QueryHostListResponse : public VirtPlugin::ResponseModel {
public:
    QueryHostListResponse() {};
    ~QueryHostListResponse() {};

    HostDataResponse GetHostData()
    {
        return m_hostData;
    }
    virtual bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_hostData)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }
private:
    HostDataResponse m_hostData;
};
};
#endif