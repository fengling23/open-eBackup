/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* Description: replication device manager
* Author: z30020916
* Create: 2022-03-26
*/
#ifndef REPLICATION_DEVICE_MANAGER
#define REPLICATION_DEVICE_MANAGER

#include <string>
#include <mutex>
#include "constant/PluginNasTypes.h"
#include "device_access/dorado/DoradoNas.h"
#include "PluginSemaphore.h"

namespace nasreplicationservice {
class ReplicationDeviceManager {
public:
    static ReplicationDeviceManager& GetInstance();
    std::shared_ptr<Module::DoradoNas> GetDeviceByIp(const std::string& mgrIp);
    void AddDevice(std::string mgrIp, std::shared_ptr<Module::DoradoNas> deviceControl);
    void RemoveDeviceFromMap(const std::string& mgrIp);
    void Signal();
    void Wait();

private:
    ReplicationDeviceManager();
    ~ReplicationDeviceManager();
    std::unordered_map<std::string, std::shared_ptr<Module::DoradoNas>> m_deviceMap;
    std::mutex m_mutex; // 保护devicemap
    PluginSemaphore m_semaphore { 1 };
};
}

#endif