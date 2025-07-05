/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief CNware获取虚拟机信息,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef CNWARE_GET_DISK_INFO_ON_STORAGE_REQUEST_H
#define CNWARE_GET_DISK_INFO_ON_STORAGE_REQUEST_H

#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
class GetDiskInfoOnStorageRequest : public CNwareRequest {
public:
    GetDiskInfoOnStorageRequest() {}
    ~GetDiskInfoOnStorageRequest() {}

    void SetVolId(const std::string &volId)
    {
        m_volId = volId;
    }

    std::string GetVolId()
    {
        return m_volId;
    }

private:
    std::string m_volId;
};
};

#endif