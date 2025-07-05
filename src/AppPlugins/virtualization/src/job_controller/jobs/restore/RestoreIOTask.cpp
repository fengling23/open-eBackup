/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file class ResotreIOTask.cpp
 * @author jwx941406
 * @brief IO任务
 * @version 0.1
 * @date 2022-06-02
 */

#include "RestoreIOTask.h"

namespace {
constexpr auto MODULE = "RestoreIOTask";
}

namespace VirtPlugin {
int32_t RestoreIOTask::Exec()
{
    m_result = SUCCESS;
    int ret = m_isArchiveRestore ? ArchiveRestoreRead() : RestoreRead();
    if (ret != SUCCESS) {
        if (m_ignoreBadBlock) {
            WARNLOG("Ignore bad block data, start addr=%ld.", m_startAddr);
            return SUCCESS;
        } else {
            m_result = FAILED;
            ERRLOG("Restore failed for read data, start addr=%ld.", m_startAddr);
            return FAILED;
        }
    }
    {
        std::lock_guard<std::mutex> lock(m_volumeHander->m_volMutex);
        ret = m_volumeHander->WriteBlocks(m_startAddr, m_bufferSize, m_buffer);
        if (ret != SUCCESS) {
            m_result = FAILED;
            ERRLOG("Failed to writeBlocks to volume.");
            return m_result;
        }
    }
    return SUCCESS;
}

int32_t RestoreIOTask::RestoreRead()
{
    if (m_volumeHander.get() == nullptr || m_repoHandler.get() == nullptr || m_buffer.get() == nullptr) {
        ERRLOG("The handler is null.");
        return FAILED;
    }
    {
        // 加锁读取数据
        std::lock_guard<std::mutex> lock(m_repoHandler->m_repoMutex);
        if (m_repoHandler->Seek(m_startAddr) != SUCCESS) {
            ERRLOG("Failed to seek file handler.");
            return FAILED;
        }
        size_t readSize = m_repoHandler->Read(m_buffer, m_bufferSize);
        if (readSize != m_bufferSize) {
            ERRLOG("Failed to read data from repo.");
            return FAILED;
        }
    }
    return SUCCESS;
}
int32_t RestoreIOTask::ArchiveRestoreRead()
{
    if (m_volumeHander.get() == nullptr || m_clientHandler == nullptr || m_buffer.get() == nullptr) {
        ERRLOG("The handler is null.");
        return FAILED;
    }
    ArchiveStreamGetFileRsq retValue{};
    if (m_clientHandler->GetFileData(m_req, retValue) != MP_SUCCESS) {
        ERRLOG("GetFileData failed, filePath: %s, offset: %llu", WIPE_SENSITIVE(m_req.filePath).c_str(),
            retValue.offset);
        return FAILED;
    }
    DBGLOG("read data from s3. offset: %llu filesize: %d m_bufferSize: %llu isEnd: %d",
        retValue.offset, retValue.fileSize, m_bufferSize, retValue.readEnd);
    if (retValue.fileSize != m_bufferSize && retValue.readEnd == 0) {
        ERRLOG("read data from s3. offset: %llu filesize: %d m_bufferSize: %llu isEnd: %d",
            retValue.offset, retValue.fileSize, m_bufferSize, retValue.readEnd);
        return FAILED;
    }
    memcpy_s(m_buffer.get(),  retValue.fileSize, retValue.data,  retValue.fileSize);
    DBGLOG("ArchiveRestoreRead SUCCESS.");
    free(retValue.data);
    retValue.data = nullptr;
    return SUCCESS;
}

void RestoreIOTask::SetIgnoreBadBlockFlag(bool flag)
{
    m_ignoreBadBlock = flag;
}
}