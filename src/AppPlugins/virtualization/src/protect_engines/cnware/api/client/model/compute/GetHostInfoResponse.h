/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file QueryHostListRequest.h
 * @author
 * @brief
 * @version 0.1
 * @date 2024-04-01
 */
#ifndef __GET_HOSTINFO_RESPONSE__
#define __GET_HOSTINFO_RESPONSE__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

class GetHostInfoResponse : public VirtPlugin::ResponseModel {
public:
    GetHostInfoResponse() {};
    ~GetHostInfoResponse() {};

    HostInfo GetHostInfo()
    {
        return m_hostData;
    }
    virtual bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_hostData)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }
private:
    HostInfo m_hostData;
};
};
#endif