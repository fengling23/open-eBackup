/* Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file FusionStorageRestApiRequest.h
 * @author WX1252978
 * @brief FusionStorageRestApiRequest
 * @version 0.1
 * @date 2023-05-30
 */

#ifndef FUSION_STORAGE_REST_APIREQUEST_H
#define FUSION_STORAGE_REST_APIREQUEST_H

#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"

VIRT_PLUGIN_NAMESPACE_BEGIN
class FusionStorageRestApiRequest : public ModelBase {
public:
    FusionStorageRestApiRequest();
    ~FusionStorageRestApiRequest();

    // 设置scopeValue类型
    virtual Scope GetScopeType() const override;

    // 设置api类型
    virtual ApiType GetApiType() override;

    Scope GetTokenType() const;
    void SetTokenType(const Scope &value);

    std::string GetMgrPort() const;
    void SetMgrPort(const std::string &value);

    std::string GetToken() const;
    void SetToken(const std::string &value);
protected:
    Scope m_tokenType;
    std::string m_mgrPort;
    std::string m_token;
};

VIRT_PLUGIN_NAMESPACE_END  // namespace VirtPlugin

#endif  // _FUSION_STORAGE_API_FACTORY_H_