/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file HCSOpServiceUtils
 * @author zwx1252978
 * @brief HCS 通过OP服务化备份时的工具
 * @version 0.1
 * @date 2023-08-22
 */

#ifndef VIRTUALIZATION_PLUGIN_HCS_OPSERVICE_UTILS_H
#define VIRTUALIZATION_PLUGIN_HCS_OPSERVICE_UTILS_H

#include <string>
#include "define/Types.h"
#include "json/json.h"
#include "common/Constants.h"
#include "protect_engines/hcs/resource_discovery/HcsMessageInfo.h"
#include "common/token_mgr/TokenDetail.h"

HCS_PLUGIN_NAMESPACE_BEGIN

class HcsOpServiceUtils {
public:
    HcsOpServiceUtils();
    virtual ~HcsOpServiceUtils();

    void GetAppEnv(const ApplicationEnvironment &appenv);
    bool GetOpServiceInfo();
    bool SetTokenInfo();
    void SetToken(const std::string &token);
    std::string GetToken() const;
    std::string GetExpireAtTime() const;
    std::string GetDomain() const;
    std::string GetRegion() const;
    std::string GetProjectId() const;
    bool GetIsOpServiceEnv() const;

private:
    ApplicationEnvironment m_appEnv;
    bool m_isOpServiceEnv { false };
    HcsOpServiceGetInfo m_hcsOpServiceGetInfo;
    HcsOpServiceTokenInfo m_hcsOpServiceTokenInfo;
};

HCS_PLUGIN_NAMESPACE_END
#endif