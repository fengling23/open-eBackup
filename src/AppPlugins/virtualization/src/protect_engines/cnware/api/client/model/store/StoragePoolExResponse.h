/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file StoragePoolExResponse.h
 * @author y30044448
 * @brief 存储池查询返回类
 * @version 0.1
 * @date 2023-11-23
 */

#ifndef __STORAGEPOOL_EX_RESPONSE_H__
#define __STORAGEPOOL_EX_RESPONSE_H__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
class StoragePoolExResponse : public VirtPlugin::ResponseModel {
public:
    StoragePoolExResponse() {}
    ~StoragePoolExResponse() {}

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

    StoragePoolExInfo GetStoragePoolInfo()
    {
        return m_data;
    }

private:
    StoragePoolExInfo m_data;
};
}
#endif