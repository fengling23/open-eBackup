/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file UpdateIpRoutePolicyRequest.h
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-03-08
 */
#ifndef __UPDATE_IPROUTE_POLICY_REQUEST__
#define __UPDATE_IPROUTE_POLICY_REQUEST__

#include <string>
#include "common/model/ModelBase.h"

using VirtPlugin::ModelBase;

VIRT_PLUGIN_NAMESPACE_BEGIN

/*
 * Request body: {"task_type":"backup","destination_ip":"192.168.115.120"}
 */
struct RequestBody {
    std::string taskType;
    std::string destinationIp;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(taskType, task_type)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(destinationIp, destination_ip)
    END_SERIAL_MEMEBER
};

class UpdateIpRoutePolicyRequest : public ModelBase {
public:
    UpdateIpRoutePolicyRequest() = default;
    ~UpdateIpRoutePolicyRequest() = default;

    Scope GetScopeType() const override;
    ApiType GetApiType() override;
    bool BuildRequestBody(std::string &body);
    void SetTaskType(const std::string &type);
    void SetDestIp(const std::string &ip);
    std::string GetDestIp();

private:
    std::string m_taskType = "backup";
    std::string m_destIp;
};

VIRT_PLUGIN_NAMESPACE_END

#endif // __UPDATE_IPROUTE_POLICY_REQUEST__