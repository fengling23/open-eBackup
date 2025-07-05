/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file TokenDetail.h
 * @author jwx941406
 * @brief token详情数据结构
 * @version 0.1
 * @date 2022-07-08
 */
#ifndef HCS_GET_TOKEN_DETAIL_H
#define HCS_GET_TOKEN_DETAIL_H

#include <vector>
#include <common/JsonHelper.h>
#include "protect_engines/hcs/common/HcsMacros.h"

namespace HcsPlugin {
struct ProjectInfo {
    std::string m_id;
    std::string m_name;
    std::string m_domianId;
    bool m_enabled;
    bool m_isDomain;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_id, id)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_name, name)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_domianId, domain_id)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_enabled, enabled)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_isDomain, is_domain)
    END_SERIAL_MEMEBER
};

struct ProjectResponse {
    std::vector<ProjectInfo> m_projects;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_projects, projects)
    END_SERIAL_MEMEBER
};
}

#endif