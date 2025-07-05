/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief CNware查询快照产生的磁盘信息,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
 
#ifndef INQUIRIES_SNAPSHOT_REQ_H
#define INQUIRIES_SNAPSHOT_REQ_H
 
#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
class InquiriesSnapshotRequest : public CNwareRequest {
public:
    InquiriesSnapshotRequest() {}
    ~InquiriesSnapshotRequest() {}
 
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