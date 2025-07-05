/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief CNware获取虚拟机信息,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef GET_VM_INTERFACE_INFO_REQUEST_H
#define GET_VM_INTERFACE_INFO_REQUEST_H

#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
class GetVMInterfaceInfoRequest : public CNwareRequest {
public:
    GetVMInterfaceInfoRequest() {}
    ~GetVMInterfaceInfoRequest() {}

    void SetDomainId(const std::string &domainId)
    {
        m_domainId = domainId;
    }

    std::string GetDomainId()
    {
        return m_domainId;
    }

private:
    std::string m_domainId;
};
};

#endif