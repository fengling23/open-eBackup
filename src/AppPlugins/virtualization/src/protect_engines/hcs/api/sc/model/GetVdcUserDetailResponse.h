/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetVdcUserDetailResponse.h
 * @author x00515795
 * @brief 获取VDC用户详细信息返回体
 * @version 0.1
 * @date 2023-01-11
 */
#ifndef HCS_GET_ACCOUNT_DETAIL_RESPONSE_H
#define HCS_GET_ACCOUNT_DETAIL_RESPONSE_H

#include "common/model/ResponseModel.h"
#include "VdcListDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class GetVdcUserDetailResponse : public ResponseModel {
public:
    GetVdcUserDetailResponse();
    ~GetVdcUserDetailResponse();

    bool Serial();
    UserDetail GetUserDetail() const;

protected:
    UserDetail m_userDetail;
};
}

#endif