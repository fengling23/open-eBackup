/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file BlockCheckTask.cpp
 * @author t00302329
 * @brief 块校验任务实现
 * @version 0.1
 * @date 2022-08-03
 */

#include "BlockCheckTask.h"
#include <openssl/sha.h>
#include "common/sha256/Sha256.h"
#ifdef WIN32
#define NOMINMAX
#include <windows.h>
#endif

namespace VirtPlugin {
int32_t BlockCheckTask::Exec()
{
    if (m_repoHandler.get() == nullptr) {
        ERRLOG("Failed. the repohandler is nullptr.");
        return FAILED;
    }
    uint64_t startAddr = m_blockID * DIRTY_RANGE_BLOCK_SIZE;
    // 最后一个块不满4M
    uint64_t bufSize =
#ifdef WIN32
        static_cast<uint64_t>(DIRTY_RANGE_BLOCK_SIZE) > (m_imgSize - startAddr) ? (m_imgSize - startAddr) :
            static_cast<uint64_t>(DIRTY_RANGE_BLOCK_SIZE);
#else
        std::min(static_cast<uint64_t>(DIRTY_RANGE_BLOCK_SIZE), m_imgSize - startAddr);
#endif
    {
        // 涉及多线程操作同一文件指针，串行读
        std::lock_guard<std::mutex> lock(m_repoHandler->m_repoMutex);
        if (m_repoHandler->Seek(startAddr) != SUCCESS) {
            m_result = FAILED;
            ERRLOG("Failed to seek block: %llu.", m_blockID);
            return m_result;
        }
        size_t readSize = m_repoHandler->Read(m_buffer, bufSize);
        if (readSize != bufSize) {
            m_result = FAILED;
            ERRLOG("Failed to read block: %llu.", m_blockID);
            return m_result;
        }
    }

    std::shared_ptr<uint8_t[]> shaBuf = std::make_unique<uint8_t[]>(SHA256_DIGEST_LENGTH);
    if (CalculateSha256::CalculateSha256Value(m_buffer, bufSize, shaBuf) != SUCCESS) {
        m_result = FAILED;
        ERRLOG("Failed to calculate sha256 checksum for block: %llu.", m_blockID);
        return m_result;
    }
    if (memcmp(shaBuf.get(), m_blockCheckSum.get(), SHA256_DIGEST_LENGTH) != 0) {
        m_result = DAMAGED;
        ERRLOG("CheckSum mismatch, block: %llu.", m_blockID);
        return m_result;
    }
    DBGLOG("Check Block sha256 success, block id: %llu, start addr: %llu.", m_blockID, startAddr);

    return SUCCESS;
}
}
