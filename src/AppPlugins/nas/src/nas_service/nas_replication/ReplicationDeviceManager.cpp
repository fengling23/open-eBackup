/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* Description: replication device manager
* Author: z30020916
* Create: 2022-03-26
*/
#include "ReplicationDeviceManager.h"

using namespace nasreplicationservice;
using namespace Module;

ReplicationDeviceManager::ReplicationDeviceManager()
{}

ReplicationDeviceManager::~ReplicationDeviceManager()
{
    m_deviceMap.clear();
}

ReplicationDeviceManager& ReplicationDeviceManager::GetInstance()
{
    static ReplicationDeviceManager inst;
    return inst;
}

void ReplicationDeviceManager::AddDevice(std::string mgrIp, std::shared_ptr<DoradoNas> deviceControl)
{
    std::lock_guard<std::mutex> lk(m_mutex);
    m_deviceMap.emplace(mgrIp, deviceControl);
}

void ReplicationDeviceManager::RemoveDeviceFromMap(const std::string& mgrIp)
{
    std::lock_guard<std::mutex> lk(m_mutex);
    auto it = m_deviceMap.begin();
    it = m_deviceMap.find(mgrIp);
    if (it != m_deviceMap.end()) {
        m_deviceMap.erase(it);
    }
}

std::shared_ptr<DoradoNas> ReplicationDeviceManager::GetDeviceByIp(const std::string& mgrIp)
{
    std::lock_guard<std::mutex> lk(m_mutex);
    auto it = m_deviceMap.begin();
    it = m_deviceMap.find(mgrIp);
    if (it != m_deviceMap.end()) {
        return it->second;
    }
    return nullptr;
}

void ReplicationDeviceManager::Wait()
{
    m_semaphore.Wait();
}

void ReplicationDeviceManager::Signal()
{
    m_semaphore.Signal();
}