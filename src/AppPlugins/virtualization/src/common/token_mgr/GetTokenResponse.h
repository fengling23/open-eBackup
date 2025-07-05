/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetTokenResponse.h
 * @author
 * @brief token查询结果类
 * @version 0.1
 * @date 2022-12-10
 */
#ifndef COMMON_GET_TOKNE_RESPONSE_H
#define COMMON_GET_TOKNE_RESPONSE_H

#include "common/token_mgr/TokenDetail.h"
#include "common/Macros.h"
#include "common/model/ResponseModel.h"

VIRT_PLUGIN_NAMESPACE_BEGIN
class GetTokenResponse : public ResponseModel {
public:
    GetTokenResponse();
    ~GetTokenResponse();

    bool Serial();
    TokenDetail GetTokenDetail() const;

protected:
    TokenDetail m_tokenDetail;
};
VIRT_PLUGIN_NAMESPACE_END

#endif