/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
#include "ChannelManager.h"
#include <iostream>
#include <sstream>
#include "log/Log.h"
using namespace std;
using namespace FilePlugin;
size_t DEFAULT_CHANNEL_NUM = 1;
namespace FilePlugin {

ChannelManager& ChannelManager::GetInstance()
{
    static ChannelManager instance;
    return instance;
}

ChannelManager::ChannelManager() = default;

bool ChannelManager::AcceptSubJob(const std::string& jobId, const std::string& subJobId,
                                  const std::string& numOfChannels)
{
    std::lock_guard<std::mutex> lock(m_mutex);
    size_t limit;
    try {
        limit = std::stoul(numOfChannels);
    } catch (const std::exception& e) {
        WARNLOG("switch string to int for limit channel num failed, err: %s", e.what());
        limit = DEFAULT_CHANNEL_NUM;
    } catch (...) {
        WARNLOG("switch string to int for limit channel num failed, unknown error");
        limit = DEFAULT_CHANNEL_NUM;
    }
 
    std::unordered_set<std::string>& subJobs = m_subJobs[jobId]; //  subjob set of jobId
    size_t currentSize = subJobs.size();
    if (currentSize < limit) {
        return true; //  允许
    }
    return false; //  拒绝
}

// add subJobId to jobId
void ChannelManager::AddSubJob(const std::string& jobId, const std::string& subJobId)
{
    std::lock_guard<std::mutex> lock(m_mutex);

    auto& subJobs = m_subJobs[jobId];//  subjob set of jobId
    size_t currentSize = subJobs.size();

    // 检查是否已经存在
    if (subJobs.find(subJobId) != subJobs.end()) {
        INFOLOG("SubJob ID: %s already exists in Job ID: %s.", subJobId.c_str(), jobId.c_str());// 已存在，不需要添加
    }
    subJobs.insert(subJobId);
    INFOLOG("Insert job to channel map success, jobId: %s, subJobId:%s, Curent size: %d",
            jobId.c_str(), subJobId.c_str(), subJobs.size());
}

// 移除subJobId
void ChannelManager::RemoveSubJob(const std::string& jobId, const std::string& subJobId)
{
    std::lock_guard<std::mutex> lock(m_mutex);
    auto it = m_subJobs.find(jobId);
    if (it != m_subJobs.end()) {
        size_t erasedCount = it->second.erase(subJobId);
        INFOLOG("Remove job from channel map, jobId: %s, subJobId: %s, Curent size: %d",
                jobId.c_str(), subJobId.c_str(), it->second.size());
        // 如果子任务集合为空，删除jobId
        if (it->second.empty()) {
            m_subJobs.erase(it);
            INFOLOG("Job ID: %s has no SubJob IDs, remove it.", jobId.c_str());
        }
    }
}

int ChannelManager::GetSubJobCount(const std::string& jobId)
{
    std::lock_guard<std::mutex> lock(m_mutex);
    auto it = m_subJobs.find(jobId);
    if (it != m_subJobs.end()) {
        return it->second.size();
    }
    return 0; // jobId not found
}

void ChannelManager::PrintSubJobs(const std::string& jobId)
{
    std::lock_guard<std::mutex> lock(m_mutex);
    auto it = m_subJobs.find(jobId);
    if (it != m_subJobs.end()) {
        const auto& subJobs = it->second;
        if (!subJobs.empty()) {
            INFOLOG("Job ID: %s has the following SubJob IDs:", jobId.c_str());
            for (const auto& subJobId : subJobs) {
                INFOLOG(" subJobId - %s", subJobId.c_str());
            }
        } else {
            INFOLOG("Job ID: %s has no SubJob IDs.", jobId.c_str());
        }
    } else {
        INFOLOG("Job ID: %s not found.", jobId.c_str());
    }
}

}