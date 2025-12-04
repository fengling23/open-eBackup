/*
* Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
* @file CertMgr.h
* @version 1.0
* @date 2022-8-12
* @author w00664380
* @brief CA证书验证管理
*/

#ifndef NAS_UTILITIES_CERMGR_H
#define NAS_UTILITIES_CERMGR_H

#include <iostream>
#include "ApplicationProtectBaseDataType_types.h"
#include "ApplicationProtectPlugin_types.h"
#include "ApplicationProtectFramework_types.h"
#include "constant/PluginServiceCommon.h"

class CertMgr {
public:
    CertMgr() {}
    ~CertMgr();
    std::string GetCertPath() const;
    std::string GetCrlPath() const;
    bool InitInfo(const AppProtect::ApplicationEnvironment& protectEnv, const std::string& jobId);
    bool IsVerify() const;
    bool IncludeRevocationList() const;
    /*
    * 若m_authExt内需要包含certification和revocationlist字段
    * 将证书信息和吊销列表信息落盘保存
    */
    bool FlushCertificationToDisk() const;
    bool FlushRevocationListToDisk() const;

    /*
    * 删除CA证书和吊销列表临时文件，
    * 通过直接删除保存证书相关信息的rootPath实现
    */
    bool RemoveCertAndRevocationListFromDisk() const;

private:
    std::string m_rootPath;
    std::string m_certPath;
    std::string m_crlPath;
    bool m_verifyStatus {false};
    AuthExtendInfo m_authExt;
    ProtectEnvExtendInfo m_protectEnvExtendInfo;
    bool SaveFile(const std::string &filePath, const std::string &content, int cycleNums = 3) const;
};

#endif  // #define NAS_UTILITIES_CERMGR_H