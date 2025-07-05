/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file EcsClient.h
 * @author jwx941406
 * @brief HCS保护引擎全局定义
 * @version 0.1
 * @date 2022-06-7-8
 */
#ifndef HCS_ECS_CLIENT_H
#define HCS_ECS_CLIENT_H

#include "log/Log.h"
#include "common/client/RestClient.h"
#include "protect_engines/hcs/api/ecs/model/LockServerRequest.h"
#include "protect_engines/hcs/api/ecs/model/LockServerResponse.h"
#include "protect_engines/hcs/api/ecs/model/UnLockServerRequest.h"
#include "protect_engines/hcs/api/ecs/model/UnLockServerResponse.h"
#include "protect_engines/hcs/api/ecs/model/GetServerDetailsRequest.h"
#include "protect_engines/hcs/api/ecs/model/GetServerDetailsResponse.h"
#include "protect_engines/hcs/api/ecs/model/GetServerListRequest.h"
#include "protect_engines/hcs/api/ecs/model/GetServerListResponse.h"
#include "protect_engines/hcs/api/ecs/model/PowerOffServerRequest.h"
#include "protect_engines/hcs/api/ecs/model/PowerOffServerResponse.h"
#include "protect_engines/hcs/api/ecs/model/PowerOnServerRequest.h"
#include "protect_engines/hcs/api/ecs/model/PowerOnServerResponse.h"
#include "protect_engines/hcs/api/ecs/model/AttachServerVolumeRequest.h"
#include "protect_engines/hcs/api/ecs/model/AttachServerVolumeResponse.h"
#include "protect_engines/hcs/api/ecs/model/DetachServerVolumeRequest.h"
#include "protect_engines/hcs/api/ecs/model/DetachServerVolumeResponse.h"
#include "protect_engines/hcs/utils/HCSTokenMgr.h"
#include "protect_engines/hcs/utils/HcsOpServiceUtils.h"
#include "protect_engines/hcs/common/HcsMacros.h"

namespace HcsPlugin {
class EcsClient : RestClient {
public:
    EcsClient(){};
    ~EcsClient(){};
    bool CheckParams(ModelBase &model) override;
    std::shared_ptr<LockServerResponse> LockServer(LockServerRequest &request);
    std::shared_ptr<UnLockServerResponse> UnLockServer(UnLockServerRequest &request);
    std::shared_ptr<GetServerListResponse> GetServerList(GetServerListRequest &request);
    std::shared_ptr<GetServerListResponse> GetServerDetailList(GetServerListRequest &request);
    std::shared_ptr<GetServerDetailsResponse> GetServerDetails(GetServerDetailsRequest &request);
    std::shared_ptr<PowerOffServerResponse> PowerOffServer(PowerOffServerRequest &request);
    std::shared_ptr<PowerOnServerResponse> PowerOnServer(PowerOnServerRequest &request);
    std::shared_ptr<DetachServerVolumeResponse> DetachServerVolume(DetachServerVolumeRequest &request);
    std::shared_ptr<AttachServerVolumeResponse> AttachServerVolume(AttachServerVolumeRequest &request);

protected:
    bool UpdateToken(ModelBase &request, std::string &tokenStr) override;
};
}  // namespace HcsPlugin

#endif