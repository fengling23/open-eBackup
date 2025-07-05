/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskRes.h
 * @author
 * @brief CNware创建快照,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef CREATE_SNAPSHOT_RES_H
#define CREATE_SNAPSHOT_RES_H


#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct TaskIdToCreateSnapshot {
    std::string mTaskId;
 
    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mTaskId, taskId);
    END_SERIAL_MEMEBER;
};
 
class CreateSnapshotResponse : public VirtPlugin::ResponseModel {
public:
    CreateSnapshotResponse() {}
    ~CreateSnapshotResponse() {}
 
    bool Serial()
    {
        if (m_body.empty()) {
            ERRLOG("Body is empty");
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_taskId)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }
 
    std::string GetTaskId()
    {
        return m_taskId.mTaskId;
    }
private:
    TaskIdToCreateSnapshot m_taskId;
};
};

#endif