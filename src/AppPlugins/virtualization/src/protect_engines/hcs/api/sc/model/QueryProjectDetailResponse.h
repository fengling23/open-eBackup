/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file QueryProjectDetailResponse.h
 * @author jwx941406
 * @brief 查询工程详情返回类
 * @version 0.1
 * @date 2022-7-10
 */
#ifndef HCS_GET_PROJECT_DETAIL_REQUEST_H
#define HCS_GET_PROJECT_DETAIL_REQUEST_H

#include "common/model/ResponseModel.h"
#include "ProjectDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class QueryProjectDetailResponse : public ResponseModel {
public:
    QueryProjectDetailResponse() {}
    ~QueryProjectDetailResponse() {}

    bool Serial();
    ProjectDetail GetProjectDetail() const;
protected:
    ProjectDetail m_projectDetail;
};
}

#endif