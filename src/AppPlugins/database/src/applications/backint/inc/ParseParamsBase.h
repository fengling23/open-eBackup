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