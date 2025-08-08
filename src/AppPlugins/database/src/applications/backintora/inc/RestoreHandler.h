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