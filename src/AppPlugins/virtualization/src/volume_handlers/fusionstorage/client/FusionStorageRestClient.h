/* Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file FusionStorageRestClient.h
 * @author WX1252978
 * @brief FusionStorageRestClietn.h
 * @version 0.1
 * @date 2023-05-30
 */

#ifndef FUSION_STORAGE_REST_CLIENT_H
#define FUSION_STORAGE_REST_CLIENT_H

#include "common/model/ModelBase.h"
#include "common/client/RestClient.h"
#include "common/token_mgr/TokenDetail.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

class FusionStorageRestClient : public RestClient {
public:
    FusionStorageRestClient();
    ~FusionStorageRestClient();

    bool CheckParams(ModelBase &model) override;

protected:
    bool UpdateToken(ModelBase &model, std::string &tokenStr);
};

VIRT_PLUGIN_NAMESPACE_END  // namespace VirtPlugin

#endif  // _FUSION_STORAGE_API_FACTORY_H_
