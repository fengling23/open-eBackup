/*
* Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
* @file CertManager.h
* @version 1.0
* @date 2024-4-12
* @author m00615939
* @brief CA证书验证管理
*/

#ifndef OBS_UTILITIES_CERT_MANAGER_H
#define OBS_UTILITIES_CERT_MANAGER_H

#include <iostream>
namespace OBSPlugin {
class CertManager {
public:
    CertManager(const std::string &rootPath, const std::string& jobId);
    explicit CertManager(const std::string& jobId);
    ~CertManager() {}
    std::string GetCAPath();
    std::string GetCAFile();
    bool SaveFile(const std::string &content);
    bool RemoveCertFile();
private:
    std::string m_rootPath;  // 证书存放根路径
    std::string m_jobId;
};
}

#endif  // #define OBS_UTILITIES_CERT_MANAGER_H