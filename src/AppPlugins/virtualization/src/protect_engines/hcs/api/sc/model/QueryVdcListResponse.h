/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file QueryVdcListResponse.h
 * @author jwx941406
 * @brief vdc列表数据返回类
 * @version 0.1
 * @date 2022-7-10
 */
#ifndef HCS_GET_VDC_LIST_REQUEST_H
#define HCS_GET_VDC_LIST_REQUEST_H

#include "common/model/ResponseModel.h"
#include "VdcListDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class QueryVdcListResponse : public ResponseModel {
public:
    QueryVdcListResponse() {}
    ~QueryVdcListResponse() {}

    bool Serial();
    VdcListDetail GetVdcListDetail() const;
protected:
    VdcListDetail m_vdcListDetail;
};
}

#endif