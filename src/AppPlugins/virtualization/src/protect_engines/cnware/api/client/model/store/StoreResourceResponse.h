/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskRes.h
 * @author
 * @brief CNware创建空的磁盘,返回消息类
 * @version 0.1
 * @date 2024-03.01
 */
#ifndef STORAGE_RESOURCE_RESPONSE_H
#define STORAGE_RESOURCE_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
 
class StoreResourceResponse : public VirtPlugin::ResponseModel {
public:
    StoreResourceResponse() {}
    ~StoreResourceResponse() {}
 
    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_taskRes)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }
 
    StoreResourceRes GetStoreResource()
    {
        return m_taskRes;
    }
private:
    StoreResourceRes m_taskRes;
};
};

#endif