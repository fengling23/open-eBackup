/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file AddNfsRequest.h
 * @author
 * @brief CNware新建存储-nfs,请求消息类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef ADD_NFS_STORAGE_REQUEST_H
#define ADD_NFS_STORAGE_REQUEST_H

#include <string>
#include "../CNwareRequest.h"
#include "common/Constants.h"

namespace CNwarePlugin {

class AddNfsStorageRequest : public CNwareRequest {
public:
    AddNfsStorageRequest() {}
    ~AddNfsStorageRequest() {}

    bool SetNfsStorageReq(const std::string &name, const std::string &hostId,
        const std::string &resourceId, const std::string &useType = "1")
    {
        AddNfsStorageReq req;
        req.m_storagePoolName = name;
        req.m_name = name;
        req.m_hostIdList.emplace_back(hostId);
        req.m_resourceId = resourceId;
        req.m_useType = useType;
        if (!Module::JsonHelper::StructToJsonString(req, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return false;
        }
        return true;
    }
};
};
#endif