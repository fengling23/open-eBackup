/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file BackintOperator.h
 * @brief BackintOperator class
 * @version 1.5
 * @date 2023.4.25
 * @author chenshuang cwx1023054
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
#include "common/JsonHelper.h"
#include "define/Types.h"

namespace backint {
class BackintTool {
public:
    BackintTool(const std::string version);
    ~BackintTool()
    {}
    uint32_t Run(int argc, char** argv);
private:
    uint32_t BackupMain(const StuParam &inParam);
    uint32_t RestoreMain(const StuParam &inParam);
    uint32_t InquireMain(const StuParam &inParam);
    uint32_t DeleteMain(const StuParam &inParam);
private:
    std::shared_ptr<ParseParamsBase> m_parseParamCls;
    std::string m_dbName;
    PlugParams m_plugParams;
    ResultParams m_resultParams;
    using BackintFunc = std::function<uint32_t(StuParam&)>;
    std::map<std::string, BackintFunc> m_backintFunMap;
    std::shared_ptr<BackupHandler> m_backupHanlder;
    std::shared_ptr<InquireHandler> m_inquireHanlder;
    std::shared_ptr<RestoreHandler> m_restoreHanlder;
};
}
#endif