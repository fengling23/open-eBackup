/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CommonJobFactory.h
 * @brief Common job factory
 * @version 1.6.0
 * @date 2023-12-11
 * @author z0080263
 */

#ifndef OBS_PLUGIN_SERVICE_COMMON_H
#define OBS_PLUGIN_SERVICE_COMMON_H

namespace OBSPlugin {
    enum class AppType {
        APPTYPE_NONE,
        APPTYPE_OBJECT_STORAGE,
        APPTYPE_INDEX,
        APPTYPE_ARCHIVE,
    };
}

#endif
