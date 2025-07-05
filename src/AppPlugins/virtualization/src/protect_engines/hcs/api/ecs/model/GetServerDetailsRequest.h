/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsRequest.h
 * @author l00601328
 * @brief EVS获取服务器详情请求模型定义
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef HCS_GET_SERVER_DETAILS_REQUEST_H
#define HCS_GET_SERVER_DETAILS_REQUEST_H

#include <string>
#include "protect_engines/hcs/common/HcsCommonInfo.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "common/token_mgr/TokenDetail.h"
#include "common/model/ModelBase.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class GetServerDetailsRequest : public ModelBase {
public:
    GetServerDetailsRequest();
    ~GetServerDetailsRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    /// <summary>
    /// 云服务器ID。
    /// </summary>
    std::string GetServerId() const;
    bool ServerIdIsSet() const;
    void UnsetServerId();
    void SetServerId(const std::string& value);

protected:
    std::string m_serverId;
    bool m_serverIdIsSet;
};
}

#endif