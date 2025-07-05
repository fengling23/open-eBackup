/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetWMInfoResponse.h
 * @author
 * @brief CNware获取虚拟机信息,返回数据子类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef GET_VM_INTERFACE_INFO_RESPONSE_H
#define GET_VM_INTERFACE_INFO_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
class GetVMInterfaceInfoResponse : public VirtPlugin::ResponseModel {
public:
    GetVMInterfaceInfoResponse() {}
    ~GetVMInterfaceInfoResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_interfaceInfo)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    BridgeInterfacesArray GetInfo()
    {
        return m_interfaceInfo;
    }

private:
    BridgeInterfacesArray m_interfaceInfo;
};
};

#endif