/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file CNwareProtectEngine.h
 * @author c00401003
 * @brief CNware请求类
 * @version 0.1
 * @date 2024-10-23
 */

#ifndef VIRTUALIZATION_PLUGIN_NUTANIXREQUEST_H
#define VIRTUALIZATION_PLUGIN_NUTANIXREQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "thrift_interface/ApplicationProtectPlugin_types.h"

using VirtPlugin::ApiType;
using VirtPlugin::Scope;
using AppProtect::Authentication;
using VirtPlugin::ModelBase;
namespace NutanixPlugin {
class NutanixRequest : public ModelBase {
public:
    NutanixRequest()
    {
        // 不使用RestClient的token重试机制;
        m_needRetry = false;
    };
    ~NutanixRequest() {};
    ApiType GetApiType();
    Scope GetScopeType() const;
    virtual bool BuildBody(std::string &body);
    std::string GetBody();
    void SetIpPort(std::string port);
    std::string GetPort() const;
    void SetResourceId(const std::string &id);
    std::string GetResourceId();
public:
    std::string url;
protected:
    std::string m_id;
    std::string m_port;
    std::string m_body;
};
};
#endif // VIRTUALIZATION_PLUGIN_CNWAREREQUEST_H
