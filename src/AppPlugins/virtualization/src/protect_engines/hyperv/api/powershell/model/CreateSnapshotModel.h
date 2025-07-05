/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file CreateSnapshotModel.h
 * @author
 * @brief CreateSnapshotModel.h
 * @version 0.1
 * @date 2023-5-23
 */

#ifndef HYPERV_CREATE_SNAPSHOT_MODEL_H
#define HYPERV_CREATE_SNAPSHOT_MODEL_H

namespace HyperVPlugin {
class CreateSnapshotResquest {
public:
	std::string m_vmName;
    std::string m_vmId;
    std::string m_consistencyLevel;
    std::string m_checkPointName;
    std::string m_endPoint;
    std::string m_authKey;
    std::string m_authPwd;
};

class CreateSnapshotResponse {
public:
	std::string m_name;
    std::string m_configDataroot;
    std::string m_instanceId;
    std::string m_configurationFile;
    std::string m_guestStateFile;
    std::string m_configurationID; // ����ID
    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_name, ElementName)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_configDataroot, ConfigurationDataRoot)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_guestStateFile, GuestStateFile)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_instanceId, InstanceID)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_configurationFile, ConfigurationFile)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_configurationID, ConfigurationID)
    END_SERIAL_MEMEBER
};
}

#endif