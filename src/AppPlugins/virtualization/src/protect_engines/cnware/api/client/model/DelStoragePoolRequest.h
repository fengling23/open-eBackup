/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DelStoragePoolRequest.h
 * @author
 * @brief CNware删除磁盘,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef CNWARE_DELETE_STORAGE_POOL_REQUEST_H
#define CNWARE_DELETE_STORAGE_POOL_REQUEST_H

#include <string>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

class DelStoragePoolRequest : public CNwareRequest {
public:
    DelStoragePoolRequest() {}
    ~DelStoragePoolRequest() {}

    void SetPoolId(const std::string &poolId)
    {
        m_poolId = poolId;
    }

    void SetDelStoragePoolRequest(const DeleteStoragePoolReq &req)
    {
        m_deleteStoragePoolReq = req;
    }

    std::string GetPoolId()
    {
        return m_poolId;
    }

    int32_t DelStoragePoolRequestToJson()
    {
        if (!Module::JsonHelper::StructToJsonString(m_deleteStoragePoolReq, m_body)) {
            ERRLOG("Convert DelStoragePoolRequest to json string failed!");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }

private:
    std::string m_poolId;
    DeleteStoragePoolReq m_deleteStoragePoolReq;
};
};

#endif