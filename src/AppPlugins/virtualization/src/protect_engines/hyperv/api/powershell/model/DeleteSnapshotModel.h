/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteSnapshotModel.h
 * @author
 * @brief DeleteSnapshotModel.h
 * @version 0.1
 * @date 2024-8-17
 */

#ifndef _HYPERV_DELETE_SNAPSHOT_MODEL_H_
#define _HYPERV_DELETE_SNAPSHOT_MODEL_H_

#include "common/CleanMemPwd.h"

namespace HyperVPlugin {
class DeleteSnapshotResquest {
public:
	std::string m_vmName;
    std::string m_vmId;
    std::string m_checkPointName;
    std::string m_checkPointInstanceId;
    std::string m_authKey;
    std::string m_authPwd;

    ~DeleteSnapshotResquest()
    {
        Module::CleanMemoryPwd(m_authPwd);
    }
};

class DeleteSnapshotResponse {
public:
    std::string m_name;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_name, ElementName)
    END_SERIAL_MEMEBER
};
}

#endif