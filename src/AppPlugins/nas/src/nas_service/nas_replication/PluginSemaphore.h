/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2021-2021. All rights reserved.
 *
 * @file PluginSemaphore.h
 * @brief Interface of PluginSemaphore
 * @version 0.1
 * @date 2022-03-30
 * @author z30020916
 * @brief
 */

#ifndef PLUGIN_SEMAPHORE_H
#define PLUGIN_SEMAPHORE_H

#include <mutex>
#include <condition_variable>
#include "log/Log.h"

namespace {
    const int MUTEX_SIZE = 1;
    const auto MODULE_NAME = "PluginSemaphore";
}

class PluginSemaphore {
public:
    explicit PluginSemaphore(int count) : m_count(count)
    {}

    void Signal()
    {
        HCP_Log(DEBUG, MODULE_NAME) << "Enter signal! : " << m_count << HCPENDLOG;
        std::unique_lock<std::mutex> lock(m_mutex);
        ++m_count;
        m_cv.notify_one();
        HCP_Log(DEBUG, MODULE_NAME) << "Finish signal! : " << m_count << HCPENDLOG;
    }

    void Wait()
    {
        HCP_Log(DEBUG, MODULE_NAME) << "Enter wait! : " << m_count << HCPENDLOG;
        std::unique_lock<std::mutex> lock(m_mutex);
        m_cv.wait(lock, [=] { return m_count > 0; });
        --m_count;
        HCP_Log(DEBUG, MODULE_NAME) << "Finish wait!" << m_count <<  HCPENDLOG;
    }

private:
    std::mutex m_mutex;
    std::condition_variable m_cv;
    int m_count { MUTEX_SIZE };
};
#endif