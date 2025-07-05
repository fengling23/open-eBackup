/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetTokenRequest.h
 * @author jwx941406
 * @brief token查询请求类
 * @version 0.1
 * @date 2022-07-08
 */
#ifndef HCS_GET_TOKNE_REQUEST_H
#define HCS_GET_TOKNE_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class GetTokenRequest : public ModelBase {
public:
    GetTokenRequest();
    ~GetTokenRequest();

    virtual Scope GetScopeType() const override;

    virtual ApiType GetApiType() override;

    Scope GetTokenType() const;
    bool TokenTypeIsSet() const;
    void SetTokenType(const Scope &value);

protected:
    Scope m_tokenType;
    bool m_tokenTypeIsSet = false;
    std::string m_platformIp;
    bool m_platformIpIsSet = false;
};
}

#endif