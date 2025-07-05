/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file AddNetworkCardRequest.h
 * @author
 * @brief CNware添加网卡,请求消息类
 * @version 0.1
 * @date 2024-05.20
 */
 
#ifndef ADD_NETWORK_CARD_REQ_H
#define ADD_NETWORK_CARD_REQ_H
 
#include <string>
#include "../CNwareRequest.h"
#include "../BuildNewVMRequest.h"

namespace CNwarePlugin {
class AddNetworkCardRequest : public CNwareRequest {
public:
    AddNetworkCardRequest() {}
    ~AddNetworkCardRequest() {}
 
    void SetDomainId(const std::string &domainId)
    {
        m_domainId = domainId;
    }
 
    std::string GetDomainId()
    {
        return m_domainId;
    }

    void SetAddBridgeInterfaceRequest(const AddBridgeInterfaceRequest &addReq)
    {
        m_addInterfaceReq = addReq;
    }

    int32_t AddNetworkCardReqToJsonString()
    {
        if (!Module::JsonHelper::StructToJsonString(m_addInterfaceReq, m_body)) {
            ERRLOG("Convert AddDiskReq to string failed.");
            return VirtPlugin::FAILED;
        }
        return VirtPlugin::SUCCESS;
    }

private:
    std::string m_domainId;
    AddBridgeInterfaceRequest m_addInterfaceReq;
};
};
 
# endif