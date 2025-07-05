/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file DiskDataPersistence.h
 * @author mwx1011302
 * @brief 卷数据一致性
 * @version 0.1
 * @date 2022-06-20
 */
#ifndef DISK_DATA_PERSISTENCE_H
#define DISK_DATA_PERSISTENCE_H

#include <boost/uuid/random_generator.hpp>
#include <boost/uuid/uuid_io.hpp>
#include <json/json.h>
#include "FusionStorageDef.h"
#include "FusionStorageCleanFile.h"
#include "common/Structs.h"

namespace VirtPlugin {
using std::shared_ptr;

class DiskDataPersistence {
public:
    DiskDataPersistence();
    ~DiskDataPersistence();

    void AddObject(const std::string &key, const std::string &value);

    void RemoveObject(const std::string &key);

    std::string GetObject(const std::string &key);

    void AppendArrayElement(const std::string &key, const std::string &value);

    void RemoveArrayElement(const std::string &key, const std::string &value);

    std::string GetFirstArrayElement(const std::string &key);

    bool ToJsonValue(const std::string &jsonStr);

    std::string ToJsonString();

    std::string GetCachedUUID();

    void Finish();

private:
    DiskDataPersistence(const DiskDataPersistence &);

    const DiskDataPersistence &operator=(const DiskDataPersistence &);

    bool IsCachedataUsefull();

    void ChangeDiskDataPersistence();

private:
    Json::Value m_cachedObjects;
    std::string m_cacheUUID;
    std::shared_ptr<FusionStorageCleanFile> m_cleanFile;
};
}

#endif  // DISK_DATA_PERSISTENCE_H