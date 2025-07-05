/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file IamClient.h
 * @author jwx941406
 * @brief Iam接口调用客户端
 * @version 0.1
 * @date 2022-07-08
 */
#ifndef HCS_IAM_CLIENT_H
#define HCS_IAM_CLIENT_H

#include "protect_engines/hcs/api/iam/model/GetTokenRequest.h"
#include "common/token_mgr/GetTokenResponse.h"
#include "protect_engines/hcs/api/iam/model/GetAdminProjectsRequest.h"
#include "protect_engines/hcs/api/iam/model/GetAdminProjectsResponse.h"
#include "common/client/RestClient.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/hcs/common/HcsCommonInfo.h"

namespace HcsPlugin {
class IamClient : public RestClient {
public:
    IamClient() {};
    ~IamClient() {};
    
    bool CheckParams(ModelBase &model) override;

    std::shared_ptr<GetTokenResponse> GetToken(GetTokenRequest &request);
    std::shared_ptr<GetTokenResponse> VerifyToken(GetTokenRequest &request);
    std::shared_ptr<GetTokenResponse> GetAdminTokenOfProject(GetTokenRequest &request, ModelBase &model);
    std::shared_ptr<GetAdminProjectsResponse> GetAdminOfProjects(GetAdminProjectsRequest &request);

private:
    std::string BuildQueryBody(GetTokenRequest &request, const Scope &tokenType);
};
}

#endif