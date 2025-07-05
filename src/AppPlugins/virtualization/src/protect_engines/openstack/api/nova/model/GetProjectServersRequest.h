/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetServerDetailsRequest.h
 * @author x00515795
 * @brief 获取项目下所有的云主机
 * @version 0.1
 * @date 2022-12-15
 */
#ifndef GET_PROJECT_SERVERS_REQUEST_H
#define GET_PROJECT_SERVERS_REQUEST_H
 
#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetProjectServersRequest : public ModelBase {
public:
    GetProjectServersRequest();
    ~GetProjectServersRequest();
 
    virtual Scope GetScopeType() const override;
    ApiType GetApiType() override;

    std::string GetServerMarker() const;
    bool ServerMarkerIsSet() const;
    void UnsetServerMarker();
    void SetServerMarker(const std::string& value);

    /// <summary>
    /// 查询返回云服务器当前页面的大小。
    /// </summary>

    int32_t GetServerLimit() const;
    bool ServerLimitIsSet() const;
    void UnsetServerLimit();
    void SetServerLimit(const int32_t& value);

protected:
    bool m_nameIsSet;
    std::string m_marker;
    bool m_markerIsSet = false;
    int32_t m_limit;
    bool m_limitIsSet = false;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif