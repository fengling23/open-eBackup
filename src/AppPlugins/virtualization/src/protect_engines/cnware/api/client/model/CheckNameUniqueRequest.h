/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file CheckNameUniqueReqest.h
 * @author
 * @brief CNware检查虚拟机名称是否唯一,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef CHECH_NAME_UNIQUE_REQUEST_H
#define CHECH_NAME_UNIQUE_REQUEST_H

#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
class CheckNameUniqueRequest : public CNwareRequest {
public:
    CheckNameUniqueRequest() {};
    ~CheckNameUniqueRequest() {};

    void SetName(const std::string &name)
    {
        m_name = name;
    }
    void SetDomainName(const std::string &domainName)
    {
        m_domainName = domainName;
    }

    std::string GetName()
    {
        return m_name;
    }
    std::string GetDomainName()
    {
        return m_domainName;
    }

private:
    std::string m_name;
    std::string m_domainName;
};
};

#endif