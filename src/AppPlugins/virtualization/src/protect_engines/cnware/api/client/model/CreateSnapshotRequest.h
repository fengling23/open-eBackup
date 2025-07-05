/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief CNware给需要备份的虚拟机打快照,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef CREATE_SNAPSHOT_REQ_H
#define CREATE_SNAPSHOT_REQ_H
 
#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {

struct CustomDomainSnapshotReq {
    std::string m_description = "";
    std::vector<std::string> m_snapDisks;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_description, description)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_snapDisks, snapDisks)
    END_SERIAL_MEMEBER
};

class CreateSnapshotRequest : public CNwareRequest {
public:
    CreateSnapshotRequest() {}
    ~CreateSnapshotRequest() {}
 
    void SetDomainId(const std::string &domainId)
    {
        m_domainId = domainId;
    }

    int32_t CustomDomainSnapshotReqToJson()
    {
        if (!Module::JsonHelper::StructToJsonString(m_customDomainSnapshotReq, m_body)) {
            ERRLOG("Convert snap info to json string failed!");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }

    void SetCustomDomainSnapshotReq(const CustomDomainSnapshotReq &customDomainSnapshotReq)
    {
        m_customDomainSnapshotReq = customDomainSnapshotReq;
    }

    std::string GetDomainId()
    {
        return m_domainId;
    }

private:
    CustomDomainSnapshotReq m_customDomainSnapshotReq;
    std::string m_domainId;
};
};
 
#endif