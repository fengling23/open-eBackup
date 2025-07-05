/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file CheckShareFileSysConfUniqueRequest.h
 * @author
 * @brief CNware检查共享文件系统配置唯一性,请求消息类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef CHECK_SHARE_FILE_SYS_CNOF_UNIQUE_REQUEST_H
#define CHECK_SHARE_FILE_SYS_CNOF_UNIQUE_REQUEST_H

#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
class CheckShareFileSysConfUniqueRequest : public CNwareRequest {
public:
    CheckShareFileSysConfUniqueRequest() {}
    ~CheckShareFileSysConfUniqueRequest() {}

    void SetQueryParam(const std::string directory, const std::string id, int32_t type)
    {
        m_directory = directory;
        m_id = id;
        m_type = type;
    }

    std::string GetDirectory()
    {
        return m_directory;
    }
    std::string GetId()
    {
        return m_id;
    }
    int32_t GetType()
    {
        return m_type;
    }
private:
    std::string m_directory;
    std::string m_id;
    int32_t m_type;
};
};
#endif