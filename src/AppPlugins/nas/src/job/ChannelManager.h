/*
* Copyright (c) Huawei Technologies Co., Ltd. 2025-2025. All rights reserved.
* Description: channel manager
* Author: q30071050
* Create: 2025-04-10
*/

#ifndef CHANNELMANAGER_H
#define CHANNELMANAGER_H

#include <unordered_map>
#include <unordered_set>
#include <mutex>
#include <string>
#include <cstddef>

namespace NasChannelManager {
class ChannelManager {
public:
    ChannelManager(const ChannelManager&) = delete;
    ChannelManager& operator=(const ChannelManager&) = delete;

    static ChannelManager& GetInstance();

    // 添加subJobId到指定的jobId
    // 返回true表示成功，false表示达到上限（busy）
    void AddSubJob(const std::string& jobId, const std::string& subJobId);

    void RemoveSubJob(const std::string& jobId, const std::string& subJobId);

    int GetSubJobCount(const std::string& jobId);

    bool AcceptSubJob(const std::string& jobId, const std::string& subJobId, const std::string& numOfChannels);

private:
    ChannelManager();

    // 存储每个jobId对应的subJobId集合
    std::unordered_map<std::string, std::unordered_set<std::string>> m_subJobs;

    std::mutex m_mutex;
};
}
#endif