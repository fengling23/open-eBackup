/*
* Copyright (c) Huawei Technologies Co., Ltd. 2025-2025. All rights reserved.
* Description: Read Dcache and FileCache for object logInc.
* Author: w30058212
* Create: 2025-03-03
*/

#ifndef OBJECT_CONFIG_MANAGER_H
#define OBJECT_CONFIG_MANAGER_H
#include <iostream>
#include <unordered_map>
#include <string>
#include <fstream>
#include <iostream>
#include "log/Log.h"

namespace OBSPlugin {
struct KeyInfo {
    int minValue;
    int maxValue;
    int defaultValue;
};

class ObjectConfigManager {
public:
    ObjectConfigManager() {
    }

    void InitBackupConfigurations();
    void InitBackupConfigurations2();
    void InitStringBackupConfigurations();
    std::string GetConfigStrFromFile(const std::string& fileName);
    std::string GetObjectStr(const std::string& key);
    int GetObjectInt(const std::string& key);
    std::string GetInnerConfigStr(const std::string& key);
    int GetInnerConfigInt(const std::string& key);

private:
    std::unordered_map<std::string, KeyInfo> m_tableIntKeyInfo;
    std::unordered_map<std::string, std::string> m_tableStringKeyInfo;
};
}
#endif