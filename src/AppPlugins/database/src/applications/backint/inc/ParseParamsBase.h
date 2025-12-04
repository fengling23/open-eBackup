/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file ParseParamsBase.h
 * @brief ParseParams base class
 * @version 1.5
 * @date 2023.4.25
 * @author chenshuang cwx1023054
 */
#ifndef PARSEPARAMSBASE_H
#define PARSEPARAMSBASE_H
#include "BackintConst.h"

namespace backint {
class ParseParamsBase {
public:
    explicit ParseParamsBase(std::string args):m_args(args){};
    virtual uint32_t ParamParse(int argc, char** argv);
    uint32_t ParamJudgment(StuParam &taskInfo);
    StuParam GetParam();
    virtual ~ParseParamsBase();
protected:
    StuParam m_stuParam;
private:
    std::string m_args;
};
}
#endif