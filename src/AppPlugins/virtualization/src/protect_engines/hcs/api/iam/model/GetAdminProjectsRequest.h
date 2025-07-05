/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetAdminProjectsRequest.h
 * @author l00601328
 * @brief 查询运营面管理员项目请求
 * @version 0.1
 * @date 2022-08-29
 */
#ifndef HCS_GET_ADMIN_PROJECTS_REQUEST_H
#define HCS_GET_ADMIN_PROJECTS_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class GetAdminProjectsRequest : public ModelBase {
public:
    GetAdminProjectsRequest();
    virtual ~GetAdminProjectsRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;
};
}

#endif