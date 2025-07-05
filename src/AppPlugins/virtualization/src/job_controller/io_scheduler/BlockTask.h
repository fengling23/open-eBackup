/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file BlockTask.h
 * @brief 任务执行体对象
 * @version 0.1
 * @date 2022-05-18
 *
 */
#ifndef __BLOCK_TASK_H__
#define __BLOCK_TASK_H__

#include <memory>
#include "common/Macros.h"
#include "common/Constants.h"

namespace VirtPlugin {
class BlockTask {
public:
    BlockTask() : m_result(0){};
    virtual ~BlockTask() = default;

    /**
     *  @brief  执行读任务
     */
    virtual int32_t Exec()
    {
        return SUCCESS;
    };
    
    /**
     *  @brief  任务执行结果
     */
    inline int32_t Result() const
    {
        return m_result;
    }

    void SetBuffer(std::shared_ptr<unsigned char[]> buffer)
    {
        m_buffer = buffer;
    }

    void SetCalcHashBuffer(std::shared_ptr<uint8_t[]> buffer)
    {
        m_calcHashBuffer = buffer;
    }

    void SetReadHashBuffer(std::shared_ptr<uint8_t[]> buffer)
    {
        m_readHashBuffer = buffer;
    }

protected:
    int32_t m_result;
    std::shared_ptr<unsigned char[]> m_buffer;
    std::shared_ptr<uint8_t[]> m_calcHashBuffer;
    std::shared_ptr<uint8_t[]> m_readHashBuffer;
};
}

#endif