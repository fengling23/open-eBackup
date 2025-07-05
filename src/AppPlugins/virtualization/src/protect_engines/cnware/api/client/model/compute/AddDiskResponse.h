/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file AddDiskResponse.h
 * @author
 * @brief CNware 添加磁盘返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef __ADD_DISK_RESPONSE__
#define __ADD_DISK_RESPONSE__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

class AddDiskResponse : public VirtPlugin::ResponseModel {
public:
    AddDiskResponse() {};
    ~AddDiskResponse() {};

    std::string GetTaskId()
    {
        return m_taskMsg.taskId;
    }

    virtual bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_taskMsg)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

private:
    TaskMsg m_taskMsg;
};

};

#endif