/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file CNwareResponse.h
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-01-30
 */

#ifndef __CNWARE_RESPONSE_H__
#define __CNWARE_RESPONSE_H__

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "CNwareAPICommon.h"

namespace CNwarePlugin {

class CNwareResponse : public VirtPlugin::ResponseModel {
public:
    CNwareResponse() = default;
    ~CNwareResponse() = default;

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
        DBGLOG("m_taskMsg %s failed.", m_body.c_str());
        return true;
    }

protected:
    TaskMsg m_taskMsg;
};

};

#endif // __CNWARE_RESPONSE_H__