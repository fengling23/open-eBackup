/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file AddNfsRequest.h
 * @author
 * @brief CNware新建存储-nfs,请求消息类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef STORAGE_RESOURCE_REQUEST_H
#define STORAGE_RESOURCE_REQUEST_H

#include <string>
#include "../CNwareRequest.h"
#include "common/Constants.h"

namespace CNwarePlugin {

class StoreResourceRequest : public CNwareRequest {
public:
    StoreResourceRequest() {}
    ~StoreResourceRequest() {}

    bool SetStoreResourceReq(std::string name, std::string storeId)
    {
        StoreResourceReq req;
        req.m_name = name;
        req.m_storeId = storeId;
        if (!Module::JsonHelper::StructToJsonString(req, m_body)) {
            ERRLOG("Convert snapinfo to json string failed!");
            return false;
        }
        return true;
    }
};
};
#endif