/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file QueryProjectDetailRequest.h
 * @author jwx941406
 * @brief 查询工程列表请求
 * @version 0.1
 * @date 2022-7-10
 */
#ifndef HCS_QUERY_PROJECT_DETAIL_REQUEST_H
#define HCS_QUERY_PROJECT_DETAIL_REQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class QueryProjectDetailRequest : public ModelBase {
public:
    QueryProjectDetailRequest();
    virtual ~QueryProjectDetailRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    // project id
    std::string GetProjectId() const;
    bool ProjectIdIsSet() const;
    void SetProjectId(const std::string &value);
protected:
    std::string m_projectId;
    bool m_projectIdIsSet;
};
}

#endif