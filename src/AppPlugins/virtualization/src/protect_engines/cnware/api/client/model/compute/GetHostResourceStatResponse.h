/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetHostResourceStatResponse.h
 * @author
 * @brief
 * @version 0.1
 * @date 2024-05-25
 */
#ifndef __GET_HOST_RESOURCE_RESPONSE__
#define __GET_HOST_RESOURCE_RESPONSE__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

class GetHostResourceStatResponse : public VirtPlugin::ResponseModel {
public:
    GetHostResourceStatResponse() {};
    ~GetHostResourceStatResponse() {};

    HostResource GetHostResourceInfo()
    {
        return m_resourceInfo;
    }
    virtual bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_resourceInfo)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }
private:
    HostResource m_resourceInfo;
};
};
#endif