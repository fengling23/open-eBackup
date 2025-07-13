/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023. All rights reserved.
 */
#pragma once

#include "VssBase.h"

#include <vector>

class VssRestore : public VssBase {
public:
	VssRestore();
    ~VssRestore();
    bool Restore(const std::string& backupXmlPath, const std::string& writerXmlPath, const std::string& guid, \
        const std::string& dataRepoPath, const std::string& restorePath);
private:
	bool RestoreInitalization(BSTR backupMetadataDocument);
    bool ActualRestoration(const std::string& dataRepoPath, const std::string& restorePath);
    bool RestoreCleanUpAndTermination();

    bool FetchWriterMetadata(VSS_ID exchangeWriterID);

    CComPtr<IVssBackupComponents> m_ppBackupComponent;
    std::vector<VSS_ID> m_pidWriterInstances;
    std::vector<CComPtr<IVssExamineWriterMetadata>> m_ppExmaineWriterMetadata;
    UINT m_pcWriterComponents;

	// Exchange Writer相关
    CComPtr<IVssExamineWriterMetadata> m_ppExchangeExamineWriterMetadata;
    CComPtr<IVssWriterComponentsExt> m_ppExchangeWriterComponentsExt;
    VSS_ID m_pidExchangeInstance;
    VSS_ID m_pidExchangeWriter;
    CComPtr<IVssWMComponent> ppExchangeWriterSelectedWMComponent;

    std::vector<BSTR> m_bstrPathToRestore;

    // 联调临时加入
    BSTR m_backupMetadataDocumentWriter;
    CComPtr<IVssExamineWriterMetadata> m_ppExchangeWriterComponentPlus;
    bool RestorePreparetionV2(VSS_ID exchangeWriterID, BSTR targetDatabaseGuid);
    void GetFileList(std::string dataDir, std::vector<std::wstring> &fileList);
    std::vector<BSTR> m_bstrFilenameToRestore;

    // 联调后续应加入
    BSTR m_backupMetadataDocument;
    BSTR m_exchangeWriterMetadataDocument;
    BSTR m_targetDatabaseGuid;
};