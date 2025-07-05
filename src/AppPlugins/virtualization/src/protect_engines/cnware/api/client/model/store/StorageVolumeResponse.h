/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskRes.h
 * @author
 * @brief CNware创建空的磁盘,返回消息类
 * @version 0.1
 * @date 2024-03.01
 */
#ifndef STORAGE_VOLUME_RESPONSE_H
#define STORAGE_VOLUME_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
 
class StorageVolumeResponse : public VirtPlugin::ResponseModel {
public:
    StorageVolumeResponse() {}
    ~StorageVolumeResponse() {}
 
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
 
    StorageVolumeRes GetStorageVolume()
    {
        return m_taskRes;
    }
private:
    StorageVolumeRes m_taskRes;
};
};

#endif