/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file CreateVHDModel.h
 * @author
 * @brief CreateVHDModel.h
 * @version 0.1
 * @date 2023-6-16
 */

#ifndef HYPERV_CREATE_VHD_MODEL_H
#define HYPERV_CREATE_VHD_MODEL_H

namespace HyperVPlugin {
class CreateVHDRequest {
public:
	std::string m_path;
    uint64_t m_size;
    std::string m_type; // fix/dynamic/differencing
    std::string m_volumeType; // vhd/vhdx
    std::string m_authKey;
    std::string m_authPwd;
};

class CreateVHDResponse {
public:
	uint64_t m_fileSize;
    uint64_t m_size;
    std::string m_id;
    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_fileSize, FileSize)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_size, Size)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_id, DiskIdentifier)
    END_SERIAL_MEMEBER
};
}

#endif