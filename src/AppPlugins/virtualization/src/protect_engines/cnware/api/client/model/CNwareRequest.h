/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file CNwareProtectEngine.h
 * @author y30044448
 * @brief CNware请求类
 * @version 0.1
 * @date 2023-11-23
 */

#ifndef VIRTUALIZATION_PLUGIN_CNWAREREQUEST_H
#define VIRTUALIZATION_PLUGIN_CNWAREREQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "thrift_interface/ApplicationProtectPlugin_types.h"

using VirtPlugin::ApiType;
using VirtPlugin::Scope;
using AppProtect::Authentication;
using VirtPlugin::ModelBase;

namespace CNwarePlugin {

class CNwareRequest : public ModelBase {
public:
    CNwareRequest() {};
    ~CNwareRequest() {};
    ApiType GetApiType();
    Scope GetScopeType() const;
    virtual bool BuildBody(const std::string &body);
    std::string GetBody();
    void SetIpPort(std::string port);
    std::string GetPort();
    void SetResourceId(const std::string &id);
    std::string GetResourceId();

public:
    std::string url;

protected:
    std::string m_id;
    std::string m_port;
    std::string m_body;
    std::string m_url;
    std::string m_method;
};
};

#endif // VIRTUALIZATION_PLUGIN_CNWAREREQUEST_H
