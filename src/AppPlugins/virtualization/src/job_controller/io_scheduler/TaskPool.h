/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file TaskPool.h
 * @brief 实现IO调度的线程池
 * @version 0.1
 * @date 2022-05-18
 *
 */
#ifndef __TASK_POOL_H__
#define __TASK_POOL_H__

#include <thread>
#include <list>
#include <memory>
#include "BlockTask.h"
#include "common/Queue.h"

namespace VirtPlugin {
using TaskOutq = std::shared_ptr<UnlimitedQueue<BlockTask>>;
using TaskInq = SingleSlotQueue<BlockTask>;

class TaskPool {
public:
    static TaskPool* GetInstance();
    ~TaskPool();
    
    /**
     *  @brief  获取线程池的输入队列
     */
    TaskInq* GetInputQueue()
    {
        return &m_inq;
    }

    size_t GetThreadNum()
    {
        return m_workers;
    };
public:
    TaskInq m_inq;
private:
    explicit TaskPool(size_t workers);
    TaskPool(const TaskPool &) = delete;
    TaskPool& operator=(const TaskPool &) = delete;
    TaskPool(TaskPool &&) = delete;
    TaskPool& operator=(TaskPool &&) = delete;
    void WorkerLoop(std::shared_ptr<unsigned char[]> buffer, std::shared_ptr<uint8_t[]> m_calcHashBuffer,
        std::shared_ptr<uint8_t[]> m_readHashBuffer);

    size_t m_workers;
    std::list<std::thread> m_threads; // 线程池工作线程
    std::shared_ptr<BlockTask> m_haltTask; // 用于通知线程池中线程的退出
    static std::mutex m_dclMutex;
    static TaskPool* m_pInst;
};
}

#endif