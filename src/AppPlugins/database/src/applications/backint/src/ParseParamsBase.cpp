/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file BackintConst.h
 * @brief common  data define
 * @version 1.5
 * @date 2023.4.25
 * @author chenshuang cwx1023054
 */
#include "ParseParamsBase.h"

namespace backint {
uint32_t ParseParamsBase::ParamParse(int argc, char** argv)
{
    return 0;
}

StuParam ParseParamsBase::GetParam()
{
    return m_stuParam;
}

ParseParamsBase::~ParseParamsBase()
{
}
}
