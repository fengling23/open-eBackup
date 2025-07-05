/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetFusionStorageRequest.h
 * @author hwx1164326
 * @brief fusionstorage token查询请求类
 * @version 0.1
 * @date 2023-05-24
 */
#ifndef HCS_GET_FUSION_STORAGE_REQUEST_H
#define HCS_GET_FUSION_STORAGE_REQUEST_H

#include "common/model/ModelBase.h"

namespace HcsPlugin {
using namespace VirtPlugin;

class GetFusionStorageRequest : public ModelBase {
public:
    GetFusionStorageRequest();
    ~GetFusionStorageRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    Scope GetTokenType() const;
    bool TokenTypeIsSet() const;

    std::string GetFusionStoragePort() const;
    void SetFusionStoragePort(const std::string &value);

    std::string GetFusionStorageUserName() const;
    void SetFusionStorageUserName(const std::string &value);

    std::string GetFusionStoragePassword() const;
    void SetFusionStoragePassword(const std::string &value);

protected:
    Scope m_tokenType;
    bool m_tokenTypeIsSet = false;
    std::string m_platformIp;
    bool m_platformIpIsSet = false;

private:
    std::string m_port;
    std::string m_userName;
    std::string m_password;
};
}

#endif