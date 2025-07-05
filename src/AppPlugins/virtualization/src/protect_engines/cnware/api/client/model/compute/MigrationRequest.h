/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file AddNfsRequest.h
 * @author
 * @brief CNware新建存储-nfs,请求消息类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef MIGRATION_REQUEST_H
#define MIGRATION_REQUEST_H

#include <string>
#include "../CNwareRequest.h"
#include "common/Constants.h"

namespace CNwarePlugin {

class MigrationRequest : public CNwareRequest {
public:
    MigrationRequest() {}
    ~MigrationRequest() {}

    void AddMigVol(const std::string &bus, const std::string &dev,
        const std::string &preallocation, const std::string &destStoragePoolId)
    {
        MigrationVol migVol;
        migVol.m_bus = bus;
        migVol.m_dev = dev;
        migVol.m_preallocation = preallocation;
        migVol.m_destStoragePoolId = destStoragePoolId;
        m_volList.emplace_back(migVol);
        return;
    }

    bool SetMigReq(const std::string &destHostId, const int32_t &min, const int32_t &max)
    {
        MigrationVolReq reqBody;
        reqBody.m_destHostId = destHostId;
        reqBody.m_migrateVols = m_volList;
        reqBody.m_downtime.m_min = min;
        reqBody.m_downtime.m_max = max;
        m_hostId = destHostId;
        if (!Module::JsonHelper::StructToJsonString(reqBody, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return false;
        }
        return true;
    }

    bool SetV2MigReq(const std::string &destHostId, const int32_t &min, const int32_t &max)
    {
        V2MigrationVolReq reqBody;
        reqBody.m_destHostId = destHostId;
        reqBody.m_diskSynchronousWrites = true;
        reqBody.m_migrateVols = m_volList;
        reqBody.m_downtime.m_min = min;
        reqBody.m_downtime.m_max = max;
        m_hostId = destHostId;
        if (!Module::JsonHelper::StructToJsonString(reqBody, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return false;
        }
        return true;
    }

private:
    std::vector<MigrationVol> m_volList;
    std::string m_hostId;
};
};
#endif