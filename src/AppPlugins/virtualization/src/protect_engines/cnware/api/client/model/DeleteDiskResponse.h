/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskResponse.h
 * @author
 * @brief CNware删除磁盘,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef DELETE_DISK_RESPONSE_H
#define DELETE_DISK_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct TaskIdToDelDisk {
    std::string mTaskId;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mTaskId, taskId);
    END_SERIAL_MEMEBER;
};

class DeleteDiskResponse : public VirtPlugin::ResponseModel {
public:
    DeleteDiskResponse() {}
    ~DeleteDiskResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_taskDelDisk)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    std::string GetTaskId()
    {
        return m_taskDelDisk.mTaskId;
    }

private:
    TaskIdToDelDisk m_taskDelDisk;
};
};

#endif