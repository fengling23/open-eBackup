/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief CNware添加空磁盘,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef ADD_EMPTY_DISK_REQ_H
#define ADD_EMPTY_DISK_REQ_H
 
#include <string>
#include "CNwareRequest.h"
#include "GetVMDiskInfoResponse.h"

namespace CNwarePlugin {
struct AddDiskReq {
    int32_t bus = 1;                // 必填
    int32_t cache = 4;          // 可选
    int64_t capacity;           // 必填
    int64_t ioHangTimeout = 1800000; // 可选
    std::string poolName;       // 必填
    std::string preallocation = "off";  // 可选
    int32_t type = 1;           // 可选
    std::string volName;        // 必填

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(bus)
    SERIAL_MEMEBER(cache)
    SERIAL_MEMEBER(capacity)
    SERIAL_MEMEBER(ioHangTimeout)
    SERIAL_MEMEBER(poolName)
    SERIAL_MEMEBER(preallocation)
    SERIAL_MEMEBER(type)
    SERIAL_MEMEBER(volName)
    END_SERIAL_MEMEBER
};

class AddEmptyDiskRequest : public CNwareRequest {
public:
    AddEmptyDiskRequest() {}
    ~AddEmptyDiskRequest() {}
 
    void SetDomainId(const std::string &domainId)
    {
        m_domainId = domainId;
    }
 
    std::string GetDomainId()
    {
        return m_domainId;
    }

    void SetAddDiskReq(AddDiskReq &addReq)
    {
        m_addDiskReq = addReq;
    }

    int32_t GetAddDiskReqString()
    {
        std::string addDiskReqStr;
        if (!Module::JsonHelper::StructToJsonString(m_addDiskReq, m_body)) {
            ERRLOG("Convert AddDiskReq to string failed.");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }

private:
    std::string m_domainId;
    AddDiskReq m_addDiskReq;
};
};
 
#endif