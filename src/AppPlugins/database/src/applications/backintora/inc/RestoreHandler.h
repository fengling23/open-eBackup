/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file ParseParamsBase.h
 * @brief backint 1.5
 * @version 1.5
 * @date 2024.11
 * @author
 */
#ifndef RESTORE_HANDLER_H
#define RESTORE_HANDLER_H

#include "BackintConst.h"
#include "threadpool/ThreadPool.h"
#include "threadpool/ThreadPoolFactory.h"

namespace backint {
class RestoreHandler {
public:
    RestoreHandler();
    ~RestoreHandler()
    {}
    uint32_t ExecRestore(const StuParam &inParam, const PlugParams &plugParam);
private:
    void GetRestoreParam(const StuParam &inParam, const PlugParams &plugParam);
    void CheckTaskResult(size_t &nJobs, bool &result);
    void RestoreTaskInner(size_t &nJobs, bool &result);
    bool ExecutTask(size_t nJobs, const StuFileData &fileData);

    uint32_t DataRestoreOra(const StuParam &inParam, StuFileInfo &fileInfo);

private:
    std::string m_pid;
    std::string m_jobId;
    std::string m_subJobId;
    std::string m_dbName;
    std::string m_cachePath;
    std::string m_dataPath;
    std::string m_backupID;
    std::string m_outputFile;
    int m_threadCount = 0;
    bool m_restoreResult = true;
    std::mutex m_writeOutFileMutex;

    uint32_t m_channels = DEFAULT_CHANNELS;
    std::shared_ptr<Module::JobScheduler> m_jsPtr;
    uint32_t m_resotreTotal = 0;
    uint32_t m_restoredCount = 0;
};
}
#endif