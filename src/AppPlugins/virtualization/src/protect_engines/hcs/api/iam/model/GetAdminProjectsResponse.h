/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetAdminProjectsResponse.h
 * @author l00601328
 * @brief 查询运营面管理员项目请求响应
 * @version 0.1
 * @date 2022-08-29
 */
#ifndef HCS_GET_ADMIN_PROJECTS_RESPONSE_H
#define HCS_GET_ADMIN_PROJECTS_RESPONSE_H

#include "common/model/ResponseModel.h"
#include "TokenDetail.h"
#include "protect_engines/hcs/common/HcsMacros.h"

using  namespace VirtPlugin;

namespace HcsPlugin {
class GetAdminProjectsResponse : public ResponseModel {
public:
    GetAdminProjectsResponse();
    ~GetAdminProjectsResponse();

    bool Serial();
    ProjectResponse GetProjectResponse() const;

protected:
    ProjectResponse m_projectResponse;
};
}

#endif