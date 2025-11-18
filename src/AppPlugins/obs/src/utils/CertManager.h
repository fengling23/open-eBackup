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