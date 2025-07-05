/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file class ResotreIOTask.h
 * @author jwx941406
 * @brief IO任务
 * @version 0.1
 * @date 2022-06-02
 */

#ifndef RESTORE_IO_TASK_H
#define RESTORE_IO_TASK_H

#include <cstdint>
#include <memory>
#include "define/Defines.h"
#include "common/Structs.h"
#include "job_controller/io_scheduler/BlockTask.h"
#include "volume_handlers/VolumeHandler.h"
#include "repository_handlers/RepositoryHandler.h"
#include "ArchiveStreamService.h"

namespace VirtPlugin {
class RestoreIOTask : public BlockTask {
public:
    RestoreIOTask(uint64_t startAddr, uint64_t bufSize, std::shared_ptr<VolumeHandler> volHandler,
        std::shared_ptr<RepositoryHandler> repoHandler)
        : m_startAddr(startAddr),
          m_bufferSize(bufSize),
          m_volumeHander(volHandler),
          m_repoHandler(repoHandler)
    {}
    RestoreIOTask(uint64_t startAddr, uint64_t bufSize, std::shared_ptr<VolumeHandler> volHandler,
        std::shared_ptr<ArchiveStreamService>& clientHandler, const ArchiveStreamGetFileReq& req)
        : m_startAddr(startAddr),
          m_bufferSize(bufSize),
          m_volumeHander(volHandler),
          m_clientHandler(clientHandler),
          m_req(req)
    {
        m_isArchiveRestore = true;
    }
    ~RestoreIOTask(){};
    int32_t Exec() override;
    void SetIgnoreBadBlockFlag(bool flag);

private:
    int32_t RestoreRead();
    int32_t ArchiveRestoreRead();
    uint64_t m_startAddr;  // 块起始地址
    uint64_t m_bufferSize; // 块大小
    std::shared_ptr<VolumeHandler> m_volumeHander;
    std::shared_ptr<RepositoryHandler> m_repoHandler;
    std::shared_ptr<ArchiveStreamService> m_clientHandler;
    bool m_isArchiveRestore {false};
    ArchiveStreamGetFileReq m_req;
    bool m_ignoreBadBlock {false};
};
}
#endif