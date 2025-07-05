/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file QueryHostListRequest.h
 * @author
 * @brief
 * @version 0.1
 * @date 2024-03-22
 */
#ifndef __QUERY_HOSTLIST_REQUEST__
#define __QUERY_HOSTLIST_REQUEST__

#include <string>
#include "protect_engines/cnware/common/Structs.h"
#include "../CNwareRequest.h"

namespace CNwarePlugin {
class QueryHostListRequest : public CNwareRequest {
public:
    QueryHostListRequest() {}
    ~QueryHostListRequest() {}

    void SetHostIds(const std::vector<std::string> &hostIds)
    {
        m_hostIds = hostIds;
    }
    std::vector<std::string> GetHostIds()
    {
        return m_hostIds;
    }
    std::string GetHostIdsString()
    {
        std::string hostIds;
        for (auto hostId : m_hostIds) {
            if (!hostIds.empty()) {
                hostIds += ",";
            }
            hostIds += hostId;
        }
        return hostIds;
    }
private:
    std::vector<std::string> m_hostIds;
};
};
#endif