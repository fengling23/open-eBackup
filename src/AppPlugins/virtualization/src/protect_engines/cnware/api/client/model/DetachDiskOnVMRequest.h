/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DetachDiskOnVMRequest.h
 * @author
 * @brief CNware删除磁盘,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef CNWARE_DETACH_DISK_REQUEST_H
#define CNWARE_DETACH_DISK_REQUEST_H

#include <string>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
class DetachDiskOnVMRequest : public CNwareRequest {
public:
    DetachDiskOnVMRequest() {}
    ~DetachDiskOnVMRequest() {}

    void SetParam(const std::string &domainId, std::string &busDev)
    {
        m_domainId = domainId;
        m_busDev = busDev;
    }

    std::string GetDomainId()
    {
        return m_domainId;
    }

    std::string GetBusDev()
    {
        return m_busDev;
    }

private:
    std::string m_domainId;
    std::string m_busDev;
};
};

#endif