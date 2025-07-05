/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file Win32Utils.cpp
 * @author
 * @brief windows virtual plugin utils
 * @version 0.1
 * @date 2023-05-016
 */
#ifdef WIN32
#include "Win32Utils.h"
#include <codecvt>

using namespace std;

std::wstring String2wstring(const std::string &s)
{
    std::wstring ws;
    ws.assign(s.begin(), s.end());
    return ws;
}

std::wstring String2WstringByUtf8(const std::string &s)
{
    std::wstring_convert<std::codecvt_utf8<wchar_t>> converter;
    return converter.from_bytes(s);
}

std::string BSTRToString(const BSTR &bStr)
{
    std::wstring_convert<std::codecvt_utf8<wchar_t>> converter;
    return converter.to_bytes(bStr);
}

BSTR StringToBSTR(const std::string& str)
{
    std::wstring_convert<std::codecvt_utf8<wchar_t>> converter;
    std::wstring wstr = converter.from_bytes(str);
    return SysAllocString(wstr.c_str());
}
#endif