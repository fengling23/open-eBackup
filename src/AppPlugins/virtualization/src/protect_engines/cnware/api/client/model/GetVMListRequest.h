/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMListRequest.h
 * @author
 * @brief CNware获取虚拟机信息,请求消息类
 * @version 0.1
 * @date 2024-02-20
 */

#ifndef GET_VM_LIST_REQUEST_H
#define GET_VM_LIST_REQUEST_H

#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
class GetVMListRequest : public CNwareRequest {
public:
    GetVMListRequest() {}
    ~GetVMListRequest() {}

    void SetQueryName(const std::string &name)
    {
        m_name = name;
    }

    std::string GetQueryName()
    {
        return m_name;
    }

private:
    std::string m_name;
};
};

#endif