/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file NfsRequest.h
 * @author
 * @brief CNware新建存储-nfs,请求消息类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef NFS_REQUEST_H
#define NFS_REQUEST_H

#include <string>
#include "../CNwareRequest.h"
#include "common/Constants.h"

namespace CNwarePlugin {

class NfsRequest : public CNwareRequest {
public:
    NfsRequest() {}
    ~NfsRequest() {}

    bool SetNfsReq(const std::string &name)
    {
        NfsReq nfsReq;
        nfsReq.m_name = name;
        if (!Module::JsonHelper::StructToJsonString(nfsReq, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return false;
        }
        return true;
    }
};
};
#endif