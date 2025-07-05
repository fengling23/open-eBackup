/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file StorageMgr.h
 * @author hwx1164326
 * @brief 存储接口管理
 * @version 0.1
 * @date 2023-06-28
 */
#ifndef HCS_DISTRIBUTED_STORAGE_MGR_H
#define HCS_DISTRIBUTED_STORAGE_MGR_H

#include <string>
#include "define/Types.h"
#include "json/json.h"
#include "curl_http/HttpClientInterface.h"
#include "volume_handlers/oceanstor/ApiOperator.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "volume_handlers/fusionstorage/client/FusionStorageClient.h"
#include "common/model/ResponseModel.h"
#include "common/client/RestClient.h"
#include "protect_engines/hcs/api/evs/EvsClient.h"
#include "protect_engines/hcs/common/HcsHttpStatus.h"

using namespace VirtPlugin;


namespace HcsPlugin {
    class DistributedStorageMgr {
    public:
        static int CheckDistributedConnection(const ControlDeviceInfo &info, std::string &errorStr);
        static int DoCheckDistributedConnection(GetFusionStorageRequest& request, AuthObj& storageAuth);
    };
}

#endif // HCS_DISTRIBUTED_STORAGE_MGR_H