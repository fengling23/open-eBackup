/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetVmInfoModel.h
 * @author
 * @brief GetVmInfoModel.h
 * @version 0.1
 * @date 2023-5-30
 */

#ifndef HYPERV_GET_VM_INFO_MODEL_H
#define HYPERV_GET_VM_INFO_MODEL_H

namespace HyperVPlugin {

class GetVMInfoResponse {
public:
    std::string m_id;
    int32_t m_generation;
    std::string m_configurationLocation;
    std::string m_checkpointFileLocation;
    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_id, Id)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_generation, Generation)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_configurationLocation, ConfigurationLocation)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_checkpointFileLocation, CheckpointFileLocation)
    END_SERIAL_MEMEBER
};

class GetVMInfoRequest {
public:
    std::string m_vmId;
    std::string m_endPoint;
    std::string m_authKey;
    std::string m_authPwd;
};
}
#endif