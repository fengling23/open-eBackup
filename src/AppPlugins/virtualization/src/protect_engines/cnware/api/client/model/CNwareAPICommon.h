/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteVMRequest.h
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-01-30
 */

#ifndef __CNWARE_API_COMMON_H__
#define __CNWARE_API_COMMON_H__

namespace CNwarePlugin {

struct TaskMsg {
    std::string taskId;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMEBER(taskId)
    END_SERIAL_MEMEBER;
};

struct ScanTaskMsg {
    TaskMsg data;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMEBER(data)
    END_SERIAL_MEMEBER;
};
}
#endif // __CNWARE_API_COMMON_H__