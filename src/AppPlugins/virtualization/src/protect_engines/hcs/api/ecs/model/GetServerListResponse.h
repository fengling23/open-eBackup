/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsResponse.h
 * @author l00601328
 * @brief EVS获取服务器列表响应模型定义
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef HCS_GET_SERVER_LIST_RESPONSE_H
#define HCS_GET_SERVER_LIST_RESPONSE_H

#include "common/JsonHelper.h"
#include "ServerListDetail.h"
#include "common/model/ResponseModel.h"
#include "protect_engines/hcs/common/HcsMacros.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class GetServerListResponse : public ResponseModel {
public:
    GetServerListResponse();
    ~GetServerListResponse();

    bool Serial();
    ProjectServerDetailList GetServerListDetail() const;

protected:
    ProjectServerDetailList m_serverListDetail;
};
}

#endif