/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ResponseModel.cpp
 * @author
 * @brief REST接口调用返回数据结构基类
 * @version 0.1
 * @date 2022-12-6
 */
#include "ResponseModel.h"

VIRT_PLUGIN_NAMESPACE_BEGIN
bool ResponseModel::Success() const
{
    return m_success;
}

bool ResponseModel::Busy(void) const
{
    return m_busy;
}

uint32_t  ResponseModel::GetHttpStatusCode() const
{
    return m_httpStatusCode;
}

std::string ResponseModel::GetHttpStatusDescribe() const
{
    return m_httpStatusDescribe;
}

int32_t ResponseModel::GetErrCode() const
{
    return m_errCode;
}

std::string ResponseModel::GetErrString() const
{
    return m_errString;
}

std::string ResponseModel::GetBody() const
{
    return m_body;
}

std::map<std::string, std::set<std::string> > ResponseModel::GetHeaders() const
{
    return m_headers;
}

std::set<std::string> ResponseModel::GetCookies() const
{
    return m_cookies;
}

uint32_t ResponseModel::GetStatusCode() const
{
    return m_statusCode;
}

void ResponseModel::SetSuccess(const bool &value)
{
    m_success = value;
}

void ResponseModel::SetBusy(const bool &value)
{
    m_busy = value;
}

void ResponseModel::SetHttpStatusCode(const uint32_t &value)
{
    m_httpStatusCode = value;
}

void ResponseModel::SetHttpStatusDescribe(const std::string &value)
{
    m_httpStatusDescribe = value;
}

void ResponseModel::SetErrCode(const int32_t &value)
{
    m_errCode = value;
}

void ResponseModel::SetErrString(const std::string &value)
{
    m_errString = value;
}

void ResponseModel::SetGetBody(const std::string &value)
{
    m_body = value;
}

void ResponseModel::SetHeaders(const std::map<std::string, std::set<std::string> > &value)
{
    m_headers = value;
}

void ResponseModel::SetCookies(const std::set<std::string> &value)
{
    m_cookies = value;
}

void ResponseModel::SetStatusCode(const uint32_t &value)
{
    m_statusCode = value;
}
VIRT_PLUGIN_NAMESPACE_END