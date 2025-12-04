/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file ParseParamsBase.h
 * @brief backint 1.5
 * @version 1.5
 * @date 2023.4.25
 * @author chenshuang cwx1023054
 */
#ifndef PARSEPARAMVONEFIVE_H
#define PARSEPARAMVONEFIVE_H
#include "BackintConst.h"
#include "ParseParamsBase.h"

namespace backint {
class ParseParamVOneFive : public ParseParamsBase {
public:
    ParseParamVOneFive(const std::string &args) : ParseParamsBase(args){};
    uint32_t ParamParse(int argc, char** argv) override;
    uint32_t ParamJudgment(StuParam &taskInfo);
    ~ParseParamVOneFive();
private:
    std::string m_reserve;
};
}
#endif