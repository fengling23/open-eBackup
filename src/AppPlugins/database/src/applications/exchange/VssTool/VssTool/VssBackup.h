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
#pragma once
#include <vector>
#include <string>
#include <iostream>
#include <map>
#include <fstream>
#include "VssBase.h"

/**
 * An Util Class, Used to automatically release a CoTaskMemAlloc allocated pointer
 * when the instance of this class goes out of scopeгиRAII)
 * (even if an exception is thrown)
 **/

const int WILDCARD_POS = 5;
const int POSTFIX_POS = 4;
const int VOLUME_COLON_SLASH_LENGTH = 3;
const int POS_EXCLUDE_VOLUME_COLON = 2;

class SnapshotSetResult {
public:
    std::vector<std::wstring> m_wSnapshotIDList;
    std::vector<VSS_ID> m_vssIdSnapshotIdList;
    std::wstring m_wSnapshotSetID;

public:
    std::vector<std::string> SnapshotIDList() const;
    std::string SnapshotSetID() const;
    std::vector<std::wstring> SnapshotIDListW() const;
    std::wstring SnapshotSetIDW() const;
};

struct BackupParam {
    std::string targetBackupPath;
    CComPtr<IVssExamineWriterMetadata> writerMetadata;
    UINT componentCount;
    std::string guid;
    std::vector<std::string> exposeList;
    std::vector<std::wstring> wVolumePathList;
};

class VssBackupWrapper : public VssBase {
public:
    VssBackupWrapper();
    ~VssBackupWrapper();

    bool ActualBackup(const std::vector<std::wstring> &wVolumePathList, const std::string &targetWriterName,
        const std::string &guid, const std::vector<std::string> targetBackupPath, SnapshotSetResult &result);
    bool DoDeleteSnapshot(const VSS_ID snapshotId);

protected:
    bool InitializeBackup();
    void UninitializeBackup();
    virtual bool InitializeBackupContect(const VSS_SNAPSHOT_CONTEXT &context);
    bool InitializeVssComponent();
    bool GatherWriterMetadataSync();
    bool DoGetWriterMetadataCount(UINT &count);
    bool DoGetWriterMetadata(const UINT totalNum, const std::string &targetWriterName, VSS_ID &resultidInstance,
        VSS_ID &resultwriterId, CComPtr<IVssExamineWriterMetadata> &resultMetadata);
    bool DoGetFileCounts(
        CComPtr<IVssExamineWriterMetadata> writerMetadata, UINT &excludeFileCount, UINT &componentCount);
    bool DoAddComponent(VSS_ID writerInstanceId, VSS_ID writerClassId,
        CComPtr<IVssExamineWriterMetadata> writerMetadata, const UINT componentCount);
    bool DoStartSnapShot(SnapshotSetResult &result);
    bool DoAddToSnapshotSet(const std::vector<std::wstring> &wVolumePathList, SnapshotSetResult &result);
    bool WaitAndCheckForAsyncOperation(IVssAsync *pAsync);
    bool PrepareForBackupSync();
    bool DoSnapshotSetSync();
    virtual std::map<std::string, std::string> ObtainBackupFileSet(CComPtr<IVssExamineWriterMetadata> writerMetadata,
        const UINT componentCount, const std::string guid, std::vector<std::string> exposeList,
        std::vector<std::wstring> wVolumePathList);
    bool GenerateExcludeFileSet(CComPtr<IVssExamineWriterMetadata> writerMetadata, const UINT excludeCount,
        std::vector<CComPtr<IVssWMFiledesc>> &excludeFileSet);
    bool BackupCompleteSync();
    bool GatherWriterStatusSync();
    bool DoSaveAsXML(CComBSTR &bstrXML);

    bool DoExposeSnapshot(VSS_ID vssSnapshotId, std::string snapshotId, std::string &shadowDir);
    void GetFileList(std::string dataDir, std::vector<std::wstring> &fileList);
    bool GetLogicalPath(const CComPtr<IVssExamineWriterMetadata> writerMetadata, const UINT componentCount,
        const std::string guid, std::string &finalLogicalPath);
    void AddLogComponentToPathList(const std::string tempBstrPath, const std::string strFileName,
        const std::vector<std::string> exposeList, const std::vector<std::wstring> wVolumePathList,
        std::map<std::string, std::string> &pathList);
    void AddNonLogComponentToPathList(const std::string tempBstrPath, const BSTR bstrFileName,
        const std::vector<std::string> exposeList, const std::vector<std::wstring> wVolumePathList,
        std::map<std::string, std::string> &pathList);

    bool BackupInitializePhase();
    bool BackupDiscoveryPhase(const std::vector<std::wstring> &wVolumePathList, const std::string &targetWriterName,
        UINT &componentCount, CComPtr<IVssExamineWriterMetadata> &writerMetadata, SnapshotSetResult &result);
    bool PreBackupPhase(std::vector<std::string> &exposeList, SnapshotSetResult &result);
    bool BackupActualPhase(BackupParam backupParam, std::string path);
    DWORD SaveXmlFile(const std::string &strPath, CComBSTR bstrBcd);
    bool DoBackupComplete();

protected:
    IVssBackupComponents *m_pVssObject = nullptr;
    bool m_initialized = false;
};