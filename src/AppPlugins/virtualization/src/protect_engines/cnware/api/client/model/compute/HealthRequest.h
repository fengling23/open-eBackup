/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file HealthRequest.h
 * @author
 * @brief 为虚拟机同步信息
 * @version 0.1
 * @date 2024-04-07
 */

#ifndef __HEALTH_REQUEST__
#define __HEALTH_REQUEST__

#include <string>
#include "protect_engines/cnware/common/Structs.h"
#include "../CNwareRequest.h"

namespace CNwarePlugin {

struct HealthVmReq {
    std::vector<std::string> domainIds;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(domainIds)
    END_SERIAL_MEMEBER
};

class HealthRequest : public CNwareRequest {
public:
    HealthRequest() {}
    ~HealthRequest() {}

    void AddToHealthDomain(const std::string &doaminId)
    {
        m_healthList.domainIds.emplace_back(doaminId);
    }

    int32_t BuildRequestBodyString()
    {
        if (!Module::JsonHelper::StructToJsonString(m_healthList, m_body)) {
            ERRLOG("Convert healthList to json string failed!");
            return VirtPlugin::FAILED;
        }
        DBGLOG("Convert to string: %s", WIPE_SENSITIVE(m_body).c_str());
        return VirtPlugin::SUCCESS;
    }

private:
    HealthVmReq m_healthList;
};
};

#endif