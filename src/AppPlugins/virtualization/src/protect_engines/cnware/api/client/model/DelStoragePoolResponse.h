/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DelStoragePoolResponse.h
 * @author
 * @brief CNware删除磁盘,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef DELETE_STORAGE_POOL_RESPONSE_H
#define DELETE_STORAGE_POOL_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

class DelStoragePoolResponse : public VirtPlugin::ResponseModel {
public:
    DelStoragePoolResponse() {}
    ~DelStoragePoolResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_data)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    std::string GetTaskId()
    {
        return m_data.m_data.mTaskId;
    }

private:
    DeleteStoragePoolResponseBody m_data;
};
};

#endif