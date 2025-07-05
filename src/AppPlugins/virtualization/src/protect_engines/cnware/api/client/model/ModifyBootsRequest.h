/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file GetVMInfoRequest.h
 * @author
 * @brief CNware获取虚拟机信息,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef MODIFY_VM_BOOTS_REQUEST_H
#define MODIFY_VM_BOOTS_REQUEST_H

#include <string>
#include "CNwareRequest.h"

namespace CNwarePlugin {
struct BootItem {
    std::string bus;
    std::string dev;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(bus);
    SERIAL_MEMEBER(dev);
    END_SERIAL_MEMEBER
};

struct UpdateDomainBootRequest {
    uint32_t bootType = 0;
    std::vector<BootItem> boots {};

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMEBER(bootType);
    SERIAL_MEMEBER(boots);
    END_SERIAL_MEMEBER
};

class ModifyBootsRequest : public CNwareRequest {
public:
    ModifyBootsRequest() {}
    ~ModifyBootsRequest() {}

    void SetDomainId(const std::string &domainId)
    {
        m_domainId = domainId;
    }

    std::string GetDomainId()
    {
        return m_domainId;
    }

    void SetUpdateDomainBootRequest(const UpdateDomainBootRequest &req)
    {
        m_req = req;
    }

    int32_t UpdateDomainBootRequestToJson()
    {
        if (m_req.boots.empty()) {
            Json::Value bodyJson;
            // boots为null时，接口会卡住，因此为空时不传入该参数
            bodyJson["bootType"] = m_req.bootType;
            Json::Value bootArray(Json::arrayValue);
            bodyJson["boots"] = bootArray;
            Json::FastWriter writer;
            m_body = writer.write(bodyJson);
            INFOLOG("Boot info: %s.", WIPE_SENSITIVE(m_body).c_str());
            return VirtPlugin::SUCCESS;
        }
        if (!Module::JsonHelper::StructToJsonString(m_req, m_body)) {
            ERRLOG("Convert update domain boots req to json string failed!");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }
private:
    std::string m_domainId;
    UpdateDomainBootRequest m_req;
};
};

#endif