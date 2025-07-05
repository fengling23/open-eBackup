/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file FusionStorageDef.h
 * @author mwx1011302
 * @brief FusionStorage common define
 * @version 0.1
 * @date 2022-06-20
 */
#ifndef FUSIONSTORAGE_DEF_H
#define FUSIONSTORAGE_DEF_H
#include <string>

namespace FusionStorageDef {
const std::string DSWARE_MGR_IP = "IP";
const std::string DSWARE_POOL_ID = "pool_id";
const std::string SNAPSHOT_VOLUMES_ATTACHED = "snapshot_volumes_attached";
const std::string BITMAP_VOLUMES_CREATED = "bitmap_volumes_created";
const std::string BITMAP_VOLUMES_ATTACHED = "bitmap_volumes_attached";
const std::string DATA_VOLUMES_ATTACHED = "data_volumes_attached";
const std::string CACHE_UUID = "cache_uuid";
}
#endif  // FUSIONSTORAGE_DEF_H