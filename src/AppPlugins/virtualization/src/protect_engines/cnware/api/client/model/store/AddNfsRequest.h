/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file AddNfsRequest.h
 * @author
 * @brief CNware新建存储-nfs,请求消息类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef ADD_NFS_REQUEST_H
#define ADD_NFS_REQUEST_H

#include <string>
#include "../CNwareRequest.h"
#include "common/Constants.h"

namespace CNwarePlugin {

class AddNfsRequest : public CNwareRequest {
public:
    AddNfsRequest() {}
    ~AddNfsRequest() {}

    bool SetNfsReq(const std::string &name, const std::string &hostId,
        const std::string &ip)
    {
        AddNfsReq addNfsReq;
        addNfsReq.m_name = name;
        addNfsReq.m_hostIdList.emplace_back(hostId);
        addNfsReq.m_ip = ip;
        if (!Module::JsonHelper::StructToJsonString(addNfsReq, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return false;
        }
        return true;
    }
};
};
#endif