/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief CNware关联主机,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef ASSOCIATE_HOST_REQ_H
#define ASSOCIATE_HOST_REQ_H
 
#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
struct RelHostReq {
    std::string mHostIdList;
 
    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mHostIdList, hostIdList)
    END_SERIAL_MEMEBER
};
 
class AssociateHostRequest : public CNwareRequest {
public:
    AssociateHostRequest() {}
    ~AssociateHostRequest() {}
 
    void SetRelHostReq(const RelHostReq relHostReq)
    {
        m_relHostReq = relHostReq;
    }

    void SetStoreId(const std::string &storeId)
    {
        m_storeId = storeId;
    }
    
    std::string GetStoreId()
    {
        return m_storeId;
    }

    int32_t AssociateHostRequestToJson()
    {
        if (!Module::JsonHelper::StructToJsonString(m_relHostReq, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }

private:
    RelHostReq m_relHostReq;
    std::string m_storeId;
};
};
#endif