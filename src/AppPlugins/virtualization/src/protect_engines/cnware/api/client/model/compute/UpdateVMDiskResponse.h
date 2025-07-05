/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file UpdateVMDiskResponse.h
 * @author
 * @brief
 * @version 0.1
 * @date 2024-03-23
 */
#ifndef __UPDATE_DOMAIN_DISK_RESPONSE__
#define __UPDATE_DOMAIN_DISK_RESPONSE__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
class UpdateVMDiskResponse : public VirtPlugin::ResponseModel {
public:
    UpdateVMDiskResponse() {};
    ~UpdateVMDiskResponse() {};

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