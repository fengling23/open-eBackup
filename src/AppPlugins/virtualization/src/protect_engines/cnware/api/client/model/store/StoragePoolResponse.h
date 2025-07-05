/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file StoragePoolResponse.h
 * @author y30044448
 * @brief 存储池查询返回类
 * @version 0.1
 * @date 2023-11-23
 */

#ifndef __STORAGEPOOL_RESPONSE_H__
#define __STORAGEPOOL_RESPONSE_H__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
class StoragePoolResponse : public VirtPlugin::ResponseModel {
public:
    StoragePoolResponse() {}
    ~StoragePoolResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_data)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    StoragePoolInfo GetStoragePoolInfo()
    {
        return m_data;
    }

private:
    StoragePoolInfo m_data;
};
}
#endif