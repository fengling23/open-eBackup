/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file QueryVMTaskResponse.h
 * @author
 * @brief CNware获取虚拟机任务信息,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef CNWARE_QUERY_VM_TASK_RESPONSE_H
#define CNWARE_QUERY_VM_TASK_RESPONSE_H

#include <string>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct VMTask {
    std::string mId;
    std::string mCode;
    std::string mName;
    std::string mDescription;
    int mStatus;
    std::string mTargetName;
    std::string mDomainId;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mId, id);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mCode, code);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mName, name);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mDescription, description);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mStatus, status);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mTargetName, targetName);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mDomainId, domainId);
    END_SERIAL_MEMEBER;
};

struct VMTaskInfo {
    std::vector<VMTask> mData;
    int32_t mTotal = 0;
    int32_t mStart = 0;
    int32_t mSize = 0;
    std::string mSort;
    std::string mOrder;
 
    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mData, data);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mTotal, total);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mStart, start);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mSize, size);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mSort, sort);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mOrder, order);
    END_SERIAL_MEMEBER;
};

class QueryVMTaskResponse : public VirtPlugin::ResponseModel {
public:
    QueryVMTaskResponse() {}
    ~QueryVMTaskResponse() {}
 
    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_vmTaskInfo)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }
 
    VMTaskInfo GetVMTaskInfo()
    {
        return m_vmTaskInfo;
    }

private:
    VMTaskInfo m_vmTaskInfo;
};
};

#endif