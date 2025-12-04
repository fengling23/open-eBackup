/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * Description: archive common
 * Author: z00581212
 * Create: 2022-07-21
 */

#ifndef ARCHIVE_COMMON_H
#define ARCHIVE_COMMON_H

#include <string>
#include <memory>

#include "message/archivestream/ArchiveStreamService.h"

#include "ArchiveClientBase.h"

// namespace FilePlugin {
enum class ArchiveClientErrorCode {
    NONE = -1,
    SUCCESS = 0,
    FAILED = 1,
    ABORT = 2,
    NASSHARE_ERROR = 3,
    EMPTY_COPY = 4,
    PARTIAL_SUCCESS = 5
};

// control client connect to archive server
class ArchiveClientControl {
public:
    virtual int InitClient(const std::vector<std::string>& ipList, int port, bool enableSSL) = 0;
    virtual int DisConnect() = 0;
    virtual int EndRecover() = 0;
};

class ArchiveClient : public ArchiveClientBase, public ArchiveClientControl {
public:
    ArchiveClient(const std::string& jobId, const std::string& copyId) : m_jobId(jobId), m_copyId(copyId) {}
    ~ArchiveClient() {}

    void SetFsId(const std::string& fsId);
    // data
    int GetFileData(const ArchiveRequest& req, ArchiveResponse& rsp) override;
    // control
    int InitClient(const std::vector<std::string>& ipList, int port, bool enableSSL) override;
    int DisConnect() override;
    int EndRecover() override;

private:
    const std::string m_jobId;
    const std::string m_copyId;
    std::string m_fsId;
    std::shared_ptr<ArchiveStreamService> m_clientHandler = std::make_shared<ArchiveStreamService>();
    ArchiveClientErrorCode m_errCode {ArchiveClientErrorCode::NONE};
    bool m_isInit {false};
};
// }
#endif // ARCHIVE_COMMON_H