/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file BuildNewVMResponse.h
 * @author
 * @brief CNware创建虚拟机,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef BUILD_NEW_VM_RESPONSE_H
#define BUILD_NEW_VM_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

struct TaskIdToBuildNewVM {
    std::string mTaskId;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mTaskId, taskId);
    END_SERIAL_MEMEBER;
};

class BuildNewVMResponse : public VirtPlugin::ResponseModel {
public:
    BuildNewVMResponse() {};
    ~BuildNewVMResponse() {};

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_taskBuildNewVM)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    std::string GetTaskId()
    {
        return m_taskBuildNewVM.mTaskId;
    }

private:
    TaskIdToBuildNewVM m_taskBuildNewVM;
};

}; // END of namespace CNwarePlugin

#endif