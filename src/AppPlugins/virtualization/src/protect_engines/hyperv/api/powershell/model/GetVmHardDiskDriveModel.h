/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetVmInfoModel.h
 * @author
 * @brief GetVmInfoModel.h
 * @version 0.1
 * @date 2023-5-30
 */

#ifndef HYPERV_GET_VM_DISK_DIRVER_MODEL_H
#define HYPERV_GET_VM_DISK_DIRVER_MODEL_H

namespace HyperVPlugin {

class VMDriveInfo {
public:
    std::string m_id;
    std::string m_path;
    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_id, Id)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_path, Path)
    END_SERIAL_MEMEBER
};

class GetVMHardDiskDriveResponse {
public:
    std::vector<VMDriveInfo> m_vmDrivers;
    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_vmDrivers, result)
    END_SERIAL_MEMEBER
};

class GetVMHardDiskDriveRequest {
public:
    std::string m_vmId;
    std::string m_endPoint;
    std::string m_authKey;
    std::string m_authPwd;
};
}
#endif