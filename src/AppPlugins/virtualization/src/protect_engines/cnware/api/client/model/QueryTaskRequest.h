/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file QueryTaskRequest.h
 * @author
 * @brief CNware获取任务信息,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef CNWARE_QUERY_TASK_REQUEST_H
#define CNWARE_QUERY_TASK_REQUEST_H

#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
enum class CNwareTaskStatus {
    CNWARE_TASK_BEFORE_START = 0,
    CNWARE_TASK_STARTED      = 1,
    CNWARE_TASK_CANCELED     = 2,
    CNWARE_TASK_SUCCESS      = 3,
    CNWARE_TASK_FAILED       = 4,
};

class QueryTaskRequest : public CNwareRequest {
public:
    QueryTaskRequest() {}
    ~QueryTaskRequest() {}

    void SetTaskId(const std::string &taskId)
    {
        m_taskId = taskId;
    }
 
    std::string GetTaskId()
    {
        return m_taskId;
    }
 
private:
    std::string m_taskId;
};
};

#endif