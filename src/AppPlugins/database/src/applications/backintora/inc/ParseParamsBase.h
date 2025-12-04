 /**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file ParseParamsBase.h
 * @brief ParseParams base class
 * @version 1.5
 * @date 2024.11
 * @author
 */
#ifndef PARSEPARAMSBASE_H
#define PARSEPARAMSBASE_H
#include "BackintConst.h"

namespace backint {
class ParseParamsBase {
public:
    explicit ParseParamsBase(std::string args):m_args(args){};
    virtual uint32_t ParamParse(int argc, char** argv) = 0;
    StuParam GetParam();
    virtual ~ParseParamsBase();
protected:
    StuParam m_stuParam;
private:
    std::string m_args;
};
}
#endif