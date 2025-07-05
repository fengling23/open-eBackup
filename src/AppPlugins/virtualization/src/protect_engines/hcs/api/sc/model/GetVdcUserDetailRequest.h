/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetVdcAccountListRequest.h
 * @author x00515795
 * @brief 获取VDC用户详细信息
 * @version 0.1
 * @date 2023-01-11
 */
#ifndef HCS_GET_ACCOUNT_DETAIL_REQUEST_H
#define HCS_GET_ACCOUNT_DETAIL_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class GetVdcUserDetailRequest : public ModelBase {
public:
    GetVdcUserDetailRequest();
    ~GetVdcUserDetailRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;
    void SetUserName(std::string userName);
    std::string GetUserName() const;

protected:
    std::string m_userName;
};
}

#endif