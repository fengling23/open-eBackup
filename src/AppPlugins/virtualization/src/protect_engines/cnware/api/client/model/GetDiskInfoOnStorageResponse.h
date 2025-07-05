/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetWMInfoResponse.h
 * @author
 * @brief CNware获取虚拟机信息,返回数据子类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef CNWARE_GET_DISK_INFO_ON_STORAGE_RESPONSE_H
#define CNWARE_GET_DISK_INFO_ON_STORAGE_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
class GetDiskInfoOnStorageResponse : public VirtPlugin::ResponseModel {
public:
    GetDiskInfoOnStorageResponse() {}
    ~GetDiskInfoOnStorageResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_diskInfo)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    CNwareDiskData GetInfo()
    {
        return m_diskInfo;
    }

private:
    CNwareDiskData m_diskInfo {};
};
};

#endif