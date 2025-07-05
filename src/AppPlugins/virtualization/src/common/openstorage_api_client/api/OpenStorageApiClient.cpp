/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file OpenStorageApiClient.cpp
 * @author h00606494
 * @brief OpenStorage API Client
 * @version 0.1
 * @date 2024-03-08
 */
#include "OpenStorageApiClient.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

namespace {
const std::string MODULE_NAME = "OpenStorageApiClient";
const int32_t RETRY_TIMES = 5;
}

std::shared_ptr<UpdateIpRoutePolicyResponse> OpenStorageApiClient::AddIpPolicy(UpdateIpRoutePolicyRequest &req)
{
    INFOLOG("Enter");
    Module::HttpRequest httpReq;
    httpReq.method = "POST";
    httpReq.url = "https://protectengine.dpa.svc.cluster.local:30173/v1/internal/deviceManager/rest/ip_rule/add";
    httpReq.isVerify = Module::CACertVerification::INTERNAL_VERIFY;
    if (!req.BuildRequestBody(httpReq.body)) {
        ERRLOG("Failed to build request body.");
        return nullptr;
    }

    std::shared_ptr<UpdateIpRoutePolicyResponse> response = std::make_shared<UpdateIpRoutePolicyResponse>();
    if (response == nullptr) {
        ERRLOG("Create UpdateIpRoutePolicyResponse pointer failed.");
        return nullptr;
    }

    if (Send(httpReq, response, RETRY_TIMES) != SUCCESS) {
        ERRLOG("Send http request failed.");
        return nullptr;
    }

    if (!response->Serial()) {
        ERRLOG("Serialize response body failed!");
        return nullptr;
    }

    DBGLOG("Call AddIpPolicy success!");
    return response;
}

VIRT_PLUGIN_NAMESPACE_END