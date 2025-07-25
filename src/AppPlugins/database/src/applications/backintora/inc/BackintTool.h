/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file BackintOperator.h
 * @brief BackintOperator class
 * @version 1.5
 * @date 2024.11
 * @author
 */
#ifndef BACKINT_H
#define BACKINT_H

#include <map>
#include <functional>
#include "ParseParamsBase.h"
#include "BackintConst.h"
#include "BackupHandler.h"
#include "InquireHandler.h"
#include "RestoreHandler.h"

namespace backint {
class BackintTool {
public:
    explicit BackintTool(const std::string version);
    ~BackintTool()
    {}
    uint32_t Run(int argc, char** argv);
private:
    uint32_t BackupMain(const StuParam &inParam);
    uint32_t RestoreMain(const StuParam &inParam);
    uint32_t InquireMain(const StuParam &inParam);
    uint32_t DeleteMain(const StuParam &inParam);
    uint32_t BackupForOracle(const StuParam &inParam);
private:
    std::string m_dirverPath;
    std::shared_ptr<ParseParamsBase> m_parseParamCls;
    std::string m_dbName;
    PlugParams m_plugParams;
    using BackintFunc = std::function<uint32_t(StuParam&)>;
    std::map<std::string, BackintFunc> m_backintFunMap;
    std::shared_ptr<BackupHandler> m_backupHanlder;
    std::shared_ptr<InquireHandler> m_inquireHanlder;
    std::shared_ptr<RestoreHandler> m_restoreHanlder;
};
}
#endif