/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file LoginHost.h
 * @author l30048621
 * @brief 使用libssh2远程登录主机执行命令
 * @version 0.1
 * @date 2024-01-21
 */
#ifndef LOGIN_HOST_H
#define LOGIN_HOST_H

#include <libssh2.h>
#include <sys/fcntl.h>
#include <arpa/inet.h>
#include "securec.h"
#include "log/Log.h"
#include "common/Macros.h"
#include "common/Constants.h"
#include "volume_handlers/fusionstorage/FusionStorageStructs.h"

VIRT_PLUGIN_NAMESPACE_BEGIN

class SshParam {
public:
    SshParam() {}
    explicit SshParam(VBSNodeInfo vbsInfo) : mIp(vbsInfo.mNodeIp), mPort(vbsInfo.mPort),
        mUserName(vbsInfo.mUserName), mPassWord(vbsInfo.mPassWord)
    {}
    ~SshParam() {}

    std::string mIp;
    int32_t mPort;
    std::string mUserName;
    std::string mPassWord;
    std::string mCommand;
};

class LoginHost {
public:
    LoginHost() {}
    ~LoginHost() {}

    int32_t RunCmd(const SshParam &input, std::string &result);
    int32_t CreateSocketConnect(const SshParam &input, int32_t &sock);

    int32_t GetOSError();
    int32_t InitSession(LIBSSH2_SESSION *session, const int32_t &sock);
    void CleanResource(LIBSSH2_CHANNEL *channel, LIBSSH2_SESSION *session);
    char* GetOSStrErr(int32_t err, char buf[], std::size_t buf_len);
    void ReadResultFromChannel(LIBSSH2_CHANNEL *channel, std::string &result);
};
VIRT_PLUGIN_NAMESPACE_END
#endif