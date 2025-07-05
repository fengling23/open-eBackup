/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DelDiskOnStorageRequest.h
 * @author
 * @brief CNware删除磁盘,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef CNWARE_DELETE_DISK_ON_STORAGE_REQUEST_H
#define CNWARE_DELETE_DISK_ON_STORAGE_REQUEST_H

#include <string>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct DeleteStorageVolumeReq {
    std::string m_deleteAffirm = "YES";

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_deleteAffirm, deleteAffirm)
    END_SERIAL_MEMEBER
};

class DelDiskOnStorageRequest : public CNwareRequest {
public:
    DelDiskOnStorageRequest() {}
    ~DelDiskOnStorageRequest() {}

    void SetVolId(const std::string &volId)
    {
        m_volId = volId;
    }

    void SetDelDiskOnStorageRequest(const DeleteStorageVolumeReq &req)
    {
        m_deleteStorageVolumeReq = req;
    }

    std::string GetVolId()
    {
        return m_volId;
    }

    int32_t DelDiskOnStorageRequestToJson()
    {
        if (!Module::JsonHelper::StructToJsonString(m_deleteStorageVolumeReq, m_body)) {
            ERRLOG("Convert DelDiskOnStorageRequest to json string failed!");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }

private:
    std::string m_volId;
    DeleteStorageVolumeReq m_deleteStorageVolumeReq;
};
};

#endif