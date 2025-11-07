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
#ifndef INQUIRE_HANDLER_H
#define INQUIRE_HANDLER_H

#include "common/JsonHelper.h"
#include "BackintConst.h"

namespace backint {
class InquireHandler {
public:
    InquireHandler()
    {}

    ~InquireHandler()
    {}

    uint32_t ExecInquire(const StuParam &inParam, const PlugParams &plugParam);
private:
    void GetInquireParam(const StuParam &inParam, const PlugParams &plugParam);
    uint32_t CreateDirIfNotExist(const std::string &inFile);
private:
    std::string m_pid;
    std::string m_jobId;
    std::string m_subJobId;
    std::string m_dbName;
    std::string m_cachePath;
    std::string m_dataPath;
    std::string m_backupID;
    std::string m_outputFile;
    std::vector<std::string> m_outputResult;
};
}

#endif