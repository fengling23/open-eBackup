/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file Uuid.h
 * @author h00606494
 * @brief 生成UUID
 * @version 0.1
 * @date 2022-06-01
 */

#ifndef UUID_H
#define UUID_H

#include <string>
#include <uuid/uuid.h>

namespace VirtPlugin {
class Uuid {
public:
    /**
     *  @brief 生成UUID
     *
     *  @param void
     *  @return 输出格式为 "CD042510-B090-4E2B-9AA0-FE43C0F991E0"的UUID字符串
     */
    static std::string GenerateUuid();
};
}

#endif // UUID_H