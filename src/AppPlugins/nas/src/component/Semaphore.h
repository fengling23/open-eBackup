/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * Description: Implementation of the semaphore mechanism
 * Author: m00615939
 * Create: 2022-07-06
 */
#ifndef APPPLUGIN_FILE_SEMAPHORE_H
#define APPPLUGIN_FILE_SEMAPHORE_H
#include <mutex>
#include <condition_variable>
namespace {
    const int MUTEX_SIZE = 1;
}

class Semaphore {
public:
    explicit Semaphore(int count) : m_count(count)
    {}

    void Signal()
    {
        std::unique_lock<std::mutex> lock(m_mutex);
        ++m_count;
        m_cv.notify_one();
    }

    void Wait()
    {
        std::unique_lock<std::mutex> lock(m_mutex);
        m_cv.wait(lock, [=] { return m_count > 0; });
        --m_count;
    }

private:
    std::mutex m_mutex;
    std::condition_variable m_cv;
    int m_count { MUTEX_SIZE };
};
#endif