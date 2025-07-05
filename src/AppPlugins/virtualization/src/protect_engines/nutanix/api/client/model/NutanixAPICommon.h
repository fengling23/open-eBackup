/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file NutanixAPICommon.h
 * @author c00401003
 * @brief
 * @version 0.1
 * @date 2024-10-30
 */

#ifndef __NUTANIX_API_COMMON_H__
#define __NUTANIX_API_COMMON_H__
#include <string>
#include "common/JsonHelper.h"

namespace NutanixPlugin {
struct TaskMsg {
    std::string taskId;

    BEGIN_SERIAL_MEMEBER;
    SERIAL_MEMBER_TO_SPECIFIED_NAME(taskId, task_uuid)
    END_SERIAL_MEMEBER;
};
}
#endif