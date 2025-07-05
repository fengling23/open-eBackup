/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskOnStorageResponse.h
 * @author
 * @brief CNware删除磁盘,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef DELETE_DISK_ON_STORAGE_RESPONSE_H
#define DELETE_DISK_ON_STORAGE_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct DeleteDiskOnStorageRespTaskId {
    std::string mTaskId;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mTaskId, taskId);
    END_SERIAL_MEMEBER;
};

struct DeleteDiskOnStorageResponseBody {
    DeleteDiskOnStorageRespTaskId m_data;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_data, data);
    END_SERIAL_MEMEBER;
};

class DeleteDiskOnStorageResponse : public VirtPlugin::ResponseModel {
public:
    DeleteDiskOnStorageResponse() {}
    ~DeleteDiskOnStorageResponse() {}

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
    DeleteDiskOnStorageResponseBody m_data;
};
};

#endif