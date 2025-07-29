/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023. All rights reserved.
 */
#pragma once
#include <vector>
#include <string>
#include <iostream>
#include <map>
#include <fstream>
#include "VssBackup.h"

class VssLogWrapper : public VssBackupWrapper {
public:
    VssLogWrapper();
    ~VssLogWrapper();

    bool InitializeBackupContect(const VSS_SNAPSHOT_CONTEXT &context) override;
    bool DoAddComponentToPathList(PVSSCOMPONENTINFO sonComponentInfo, CComPtr<IVssWMComponent> pSonComponent,
        std::vector<std::string> exposeList, std::vector<std::wstring> wVolumePathList,
        std::map<std::string, std::string> &pathList);
    std::map<std::string, std::string> ObtainBackupFileSet(CComPtr<IVssExamineWriterMetadata> writerMetadata,
        const UINT componentCount, const std::string guid, std::vector<std::string> exposeList,
        std::vector<std::wstring> wVolumePathList) override;
};