/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file PowerOffServerRequest.h
 * @author l00601328
 * @brief ECS关闭云服务器请求模型定义
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef HCS_POWER_OFF_SERVER_REQUEST_H
#define HCS_POWER_OFF_SERVER_REQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/hcs/common/HcsCommonInfo.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class PowerOffServerRequest : public ModelBase {
public:
    PowerOffServerRequest();
    ~PowerOffServerRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;
    
    /// <summary>
    /// 云服务器ID。
    /// </summary>
    std::string GetServerId() const;
    bool ServerIdIsSet() const;
    void UnsetServerId();
    void SetServerId(const std::string &value);

protected:
    std::string m_serverId;
    bool m_serverIdIsSet;
};
}

#endif