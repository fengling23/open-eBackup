/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file KubeClient.h
 * @author l00650874
 * @brief Kubernetes客户端
 * @version 0.1
 * @date 2022-06-07
 */
#ifndef VIRTUALIZATION_PLUGIN_KUBECLIENT_H
#define VIRTUALIZATION_PLUGIN_KUBECLIENT_H

#include <string>
#include "protect_engines/kubernetes/common/KubeMacros.h"
#include "protect_engines/kubernetes/common/KubeCommonInfo.h"
#include "curl_http/CurlHttpClient.h"
#include "curl_http/HttpClientInterface.h"

namespace KubernetesPlugin {

class KubeClient {
public:
    KubeClient();

    ~KubeClient();

    void InitHttpRequest(Module::HttpRequest &req);

    int32_t SendRequest(const Module::HttpRequest &httpParam, HttpResponseInfo &httpResponse);

    int32_t CheckAccessAuthentication(const AccessAuthParam &accessAuth, const std::string &url,
                                              HttpResponseInfo &httpResponse);

private:
    int32_t Send(const Module::HttpRequest &req, HttpResponseInfo &httpResponse);

    bool IsNetworkError(const uint32_t statusCode) const;
};
}

#endif // VIRTUALIZATION_PLUGIN_KUBECLIENT_H