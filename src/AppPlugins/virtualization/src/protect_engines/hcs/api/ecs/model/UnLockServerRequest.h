/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file UnLockServerRequest.h
 * @author l00601328
 * @brief ECS解锁云服务器请求模型定义
 * @version 0.1
 * @date 2022-06-7-8
 */
#ifndef HCS_UN_LOCK_SERVER_REQUEST_H
#define HCS_UN_LOCK_SERVER_REQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/hcs/common/HcsCommonInfo.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class UnLockServerRequest : public ModelBase {
public:
    UnLockServerRequest();
    ~UnLockServerRequest();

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