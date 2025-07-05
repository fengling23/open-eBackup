/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 * @file PSClient.h
 * @author
 * @brief PowerShell调用接口定义
 * @version 0.1
 * @date 2023-5-19
 */

#ifndef PS_CLIENT_H
#define PS_CLIENT_H

#include <json/json.h>
#include "common/JsonHelper.h"
#include "log/Log.h"
#include "protect_engines/hyperv/api/powershell/model/CreateSnapshotModel.h"
#include "protect_engines/hyperv/api/powershell/model/GetVMVolumesModel.h"
#include "protect_engines/hyperv/api/powershell/model/ReferrencePointModel.h"
#include "protect_engines/hyperv/api/powershell/model/GetVmInfoModel.h"
#include "protect_engines/hyperv/api/powershell/model/GetVmHardDiskDriveModel.h"
#include "protect_engines/hyperv/api/powershell/model/CreateVHDModel.h"
#include "protect_engines/hyperv/api/powershell/model/DeleteSnapshotModel.h"

using namespace HyperVPlugin;
namespace HyperVPlugin {

struct ActionResultRes {
    int32_t m_code = 0;
    int64_t m_bodyErr = 0;
    std::string m_message;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_code, code)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_bodyErr, bodyErr)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_message, message)
    END_SERIAL_MEMEBER
};

class Auth {
public:
    std::string m_authKey;
    std::string m_authPwd;

    ~Auth()
    {
        Module::CleanMemoryPwd(m_authPwd);
    }
};

class PSClient {
public:
    PSClient() {};
    ~PSClient() {};
    std::shared_ptr<CreateSnapshotResponse> CreateCheckPoint(CreateSnapshotResquest &request);
    std::shared_ptr<GetVMVolumesResponse> GetVMVolumes(GetVMVolumesRequest &request);
    std::shared_ptr<ReferrencePointResponse> ConvertCheckPoint(ReferrencePointResquest &request);
    std::shared_ptr<GetVMInfoResponse> GetVmInfo(GetVMInfoRequest &request);
    std::shared_ptr<GetVMHardDiskDriveResponse> GetVmDrive(GetVMHardDiskDriveRequest &request);
    bool DeleteReferPointExcept(ReferrencePointResquest &request);
    std::shared_ptr<CreateVHDResponse> CreateVHD(CreateVHDRequest &request);
    bool DeleteSpecificSnapshot(DeleteSnapshotResquest &request);
    bool IsAddClusterSuccess(Auth &auth, const std::string &vmId);
    std::shared_ptr<GetClusterSharedVolumeResponse> PSClient::GetClusterSharedVolume(Auth &auth);

private:
    template<typename T>
    ActionResultRes Executor(const std::string &command, T &res, Auth &auth,
        const Json::Value &param = Json::Value());
    bool CheckResultValid(const Json::Value &result);
};
}

#endif // PS_CLIENT_H