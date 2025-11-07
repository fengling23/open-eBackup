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