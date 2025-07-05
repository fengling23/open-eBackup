/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file Win32Utils.h
 * @author
 * @brief virtual plugin utils
 * @version 0.1
 * @date 2023-05-016
 */
#ifndef WIN32_UTILS_H
#define WIN32_UTILS_H
#ifdef WIN32
#include <string>
#include <vector>
#include <iostream>
#include <log/Log.h>
#include <comdef.h>

std::wstring String2wstring(const std::string &s);
std::wstring String2WstringByUtf8(const std::string &s);
std::string BSTRToString(const BSTR &bstr);
BSTR StringToBSTR(const std::string& str);
#endif
#endif
