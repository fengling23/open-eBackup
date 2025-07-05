/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file QueryResourceListResponse.h
 * @author jwx941406
 * @brief 查询工程列表返回类
 * @version 0.1
 * @date 2022-7-10
 */
#ifndef HCS_QUERY_RESOURCE_LIST_RESPONSE_H
#define HCS_QUERY_RESOURCE_LIST_RESPONSE_H

#include "common/model/ResponseModel.h"
#include "ResourceListDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class QueryResourceListResponse : public ResponseModel {
public:
    QueryResourceListResponse() {}
    ~QueryResourceListResponse() {}

    bool Serial();
    ResourceListDetail GetResourceListDetail() const;
protected:
    ResourceListDetail m_resourceListDetail;
};
}

#endif