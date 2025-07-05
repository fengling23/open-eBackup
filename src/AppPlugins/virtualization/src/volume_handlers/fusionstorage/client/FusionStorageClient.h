/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file FusionstorageClient.h
 * @author hwx1164326
 * @brief fusionstorage接口调用客户端
 * @version 0.1
 * @date 2023-05-24
 */
#ifndef HCS_FUSION_STORAGE_CLIENT_H
#define HCS_FUSION_STORAGE_CLIENT_H

#include "common/client/RestClient.h"
#include "GetFusionStorageRequest.h"
#include "common/model/ResponseModel.h"

namespace HcsPlugin {
class FusionStorageClient : public RestClient {
public:
    FusionStorageClient() {};
    ~FusionStorageClient() {};

    bool CheckParams(ModelBase &model) override;

    std::shared_ptr<ResponseModel> GetToken(GetFusionStorageRequest &request, AuthObj &storageAuth);

private:
    std::string BuildQueryBody(GetFusionStorageRequest &request);
};
}

#endif