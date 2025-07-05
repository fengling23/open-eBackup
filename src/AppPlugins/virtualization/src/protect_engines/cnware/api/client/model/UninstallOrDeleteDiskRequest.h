/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file UninstallOrDeleteDiskReq.h
 * @author
 * @brief CNware删除或卸载磁盘,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef UNINSTALL_OR_DELETE_DISK_REQUEST_H
#define UNINSTALL_OR_DELETE_DISK_REQUEST_H

#include <string>
#include <common/JsonHelper.h>
#include "common/Constants.h"
#include "CNwareRequest.h"

namespace CNwarePlugin {

enum class DeleteType {
    TYPE_DELETE,
    TYPE_UNINSTALL
};

class UninstallOrDeleteDiskRequest : public CNwareRequest {
public:
    UninstallOrDeleteDiskRequest() {}
    ~UninstallOrDeleteDiskRequest() {}

    int32_t SetParam(std::string domainId, std::string volId, int32_t deleteType)
    {
        if (deleteType != static_cast<int32_t>(DeleteType::TYPE_DELETE) &&
            deleteType != static_cast<int32_t>(DeleteType::TYPE_UNINSTALL)) {
            ERRLOG("DeleteType is invalid, deleteType is: %d", deleteType);
            return VirtPlugin::FAILED;
        }

        m_domainId = domainId;
        m_volId = volId;
        m_deleteType = deleteType;
        return VirtPlugin::SUCCESS;
    }

    std::string GetDomainId()
    {
        return m_domainId;
    }
    std::string GetVolId()
    {
        return m_volId;
    }
    int32_t GetDeleteType()
    {
        return m_deleteType;
    }

private:
    std::string m_domainId;
    std::string m_volId;
    int32_t m_deleteType = 0;
};
};

#endif