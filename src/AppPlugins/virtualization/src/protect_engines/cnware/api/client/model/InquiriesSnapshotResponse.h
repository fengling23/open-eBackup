/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteDiskRes.h
 * @author
 * @brief CNware创建快照,返回消息类
 * @version 0.1
 * @date 2024-01.27
 */
#ifndef INQUIRIES_SNAPSHOT_RES_H
#define INQUIRIES_SNAPSHOT_RES_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct SnapshotDiskInfo {
    std::string m_storagePoolId;
    std::string m_storagePoolName;
    std::string m_volName;
    std::string m_volId;
    std::string m_originVolId;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_storagePoolId, storagePoolId);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_storagePoolName, storagePoolName);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_volName, volName);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_volId, volId);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_originVolId, originVolId);
    END_SERIAL_MEMEBER;
};

struct InquiriesSnapshotInfo {
    std::string m_id;
    std::string m_domainId;
    std::string m_hostId;
    std::string m_remark;
    std::vector<SnapshotDiskInfo> m_diskInfoList;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_id, id);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_domainId, domainId);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_hostId, hostId);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_remark, remark);
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_diskInfoList, diskInfoList);
    END_SERIAL_MEMEBER;
};

class InquiriesSnapshotResponse : public VirtPlugin::ResponseModel {
public:
    InquiriesSnapshotResponse() {}
    ~InquiriesSnapshotResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            ERRLOG("Body is empty");
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_content)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    InquiriesSnapshotInfo GetInquiriesSnapshotInfo()
    {
        return m_content;
    }

private:
    InquiriesSnapshotInfo m_content;
};
};

#endif