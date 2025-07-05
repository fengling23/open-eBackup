/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file MigrateHostsRequest.h
 * @author
 * @brief CNware主机迁移,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef MIGRATE_HOSTS_REQUEST_H
#define MIGRATE_HOSTS_REQUEST_H

#include <string>
#include <common/JsonHelper.h>
#include "CNwareRequest.h"
#include "common/Constants.h"

namespace CNwarePlugin {
struct BodyOfMigrateHostsReq {
    std::string mClusterId;
    std::string mHostId;
    std::string mPoolId;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mClusterId, clusterId)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mHostId, hostId)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mPoolId, poolId)
    END_SERIAL_MEMEBER
};
class MigrateHostsRequest : public CNwareRequest {
public:
    MigrateHostsRequest() {}
    ~MigrateHostsRequest() {}

    void SetTaskId(const std::string clusterId, const std::string hostId, const std::string poolId)
    {
        m_migrateHostsReq.mClusterId = clusterId;
        m_migrateHostsReq.mHostId = hostId;
        m_migrateHostsReq.mPoolId = poolId;
    }

    int32_t MigrateHostsReqToJson()
    {
        if (!Module::JsonHelper::StructToJsonString(m_migrateHostsReq, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }

private:
    BodyOfMigrateHostsReq m_migrateHostsReq;
};
};  // End namespase CNwarePlugin
#endif  // GET_TASK_DETAIL_REQUEST_H