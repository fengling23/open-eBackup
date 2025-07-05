/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file OpenStorageApiClient.h
 * @author h00606494
 * @brief OpenStorage API Client
 * @version 0.1
 * @date 2024-03-08
 */
#ifndef __OPENSTORAGE_API_CLIENT_H__
#define __OPENSTORAGE_API_CLIENT_H__

#include <string>
#include "common/Constants.h"
#include "common/Macros.h"
#include "common/httpclient/HttpClient.h"
#include "common/openstorage_api_client/api/network/model/UpdateIpRoutePolicyRequest.h"
#include "common/openstorage_api_client/api/network/model/UpdateIpRoutePolicyResponse.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

class OpenStorageApiClient : public HttpClient {
public:
    OpenStorageApiClient() = default;
    virtual ~OpenStorageApiClient() = default;

    std::shared_ptr<UpdateIpRoutePolicyResponse> AddIpPolicy(UpdateIpRoutePolicyRequest &req);
};

VIRT_PLUGIN_NAMESPACE_END

#endif // __OPENSTORAGE_API_CLIENT_H__