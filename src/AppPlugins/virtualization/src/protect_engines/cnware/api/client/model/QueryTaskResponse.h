/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file QueryTaskResponse.h
 * @author
 * @brief CNware获取任务信息,返回数据子类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef CNWARE_QUERY_TASK_RESPONSE_H
#define CNWARE_QUERY_TASK_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

struct CNWareTaskResponse {
    std::string m_id;
    std::string m_name;
    std::string m_hostId;
    int32_t m_status = 0;
    std::string m_stepDesc;
    std::string m_targetName;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_id, id);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_name, name);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_hostId, hostId);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_status, status);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_stepDesc, stepDesc);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_targetName, targetName);
    END_SERIAL_MEMEBER;
};

class QueryTaskResponse : public VirtPlugin::ResponseModel {
public:
    QueryTaskResponse() {}
    ~QueryTaskResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_cwTaskInfo)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    int32_t GetTaskStatus()
    {
        return m_cwTaskInfo.m_status;
    }

    std::string GetTaskStepDesc()
    {
        return m_cwTaskInfo.m_stepDesc;
    }

    CNWareTaskResponse GetInfo()
    {
        return m_cwTaskInfo;
    }

private:
    CNWareTaskResponse m_cwTaskInfo;
};
};

#endif