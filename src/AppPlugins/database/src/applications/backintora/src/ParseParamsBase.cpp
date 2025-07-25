/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file ParseParamsBase.cpp
 * @brief param class
 * @version 1.5
 * @date 2024.11
 * @author
 */
#include "ParseParamsBase.h"

namespace backint {
StuParam ParseParamsBase::GetParam()
{
    return m_stuParam;
}

ParseParamsBase::~ParseParamsBase()
{
}
}
