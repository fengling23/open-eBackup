/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file HCSTokenMgr.h
 * @author m30033553
 * @brief HCS Token管理
 * @version 0.1
 * @date 2023-03-13
 */
#ifndef VIRTUALIZATION_PLUGIN_HCS_TOKEN_MGR_H
#define VIRTUALIZATION_PLUGIN_HCS_TOKEN_MGR_H

#include <mutex>
#include "common/token_mgr/BaseTokenMgr.h"
#include "common/token_mgr/GetTokenResponse.h"
#include "common/model/ModelBase.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/hcs/api/iam/model/GetTokenRequest.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class HCSTokenMgr : public BaseTokenMgr {
public:
    HCSTokenMgr() {};
    ~HCSTokenMgr() {};
    static HCSTokenMgr& GetInstance();
    bool ReacquireToken(ModelBase &model, std::string &tokenValue) override;

protected:
    void ReplaceProjectId(const std::string apiType, const std::string &newId, std::string &url, bool isOpService = false);
    std::string GetTokenKey(ModelBase &model) override;
    bool ParseEndpoint(ModelBase &model, const TokenInfo &tokenInfo, std::string &endPoint) override;
    void InitGetTokenRequest(GetTokenRequest &getTokenRequeset, ModelBase &model);
};
}

#endif // VIRTUALIZATION_PLUGIN_HCS_TOKEN_MGR_H
