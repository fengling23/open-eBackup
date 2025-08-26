/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file InquireHandler.h
 * @brief inquire hanlder
 * @version 1.5
 * @date 2023.4.28
 * @author lixilong lwx1101878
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