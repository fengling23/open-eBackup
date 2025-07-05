/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file StoragePoolRequest.h
 * @author y30044448
 * @brief 存储池查询请求类
 * @version 0.1
 * @date 2024-02-29
 */

#ifndef __STORAGEPOOL_REQUEST_H__
#define __STORAGEPOOL_REQUEST_H__

namespace CNwarePlugin {

class StoragePoolRequest : public CNwareRequest {
public:
    explicit StoragePoolRequest(std::string hostId) : m_hostId(hostId) {}
    ~StoragePoolRequest() {}

    std::string GetHostId()
    {
        return m_hostId;
    }

private:
    std::string m_hostId;
};
} /* namespace CNwarePlugin */
#endif