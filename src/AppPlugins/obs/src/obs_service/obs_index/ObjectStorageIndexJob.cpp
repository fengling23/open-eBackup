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
#include "ObjectStorageIndexJob.h"
#include <algorithm>
#include <future>
#include "system/System.hpp"
#include "client/ClientInvoke.h"
#include "constant/PluginConstants.h"
#include "constant/ErrorCode.h"
#include "common/EnvVarManager.h"
#include "common/Thread.h"

using namespace std;
using namespace AppProtect;
using namespace Module;
using namespace OBSPlugin;

namespace {
    constexpr auto MODULE = "ObjectStorageIndex";
    constexpr auto INDEXPATHDIVIDERMARK = "DEE-SHARE";
    constexpr auto RFI = "rfi";
    constexpr uint32_t SEND_ADDNEWJOB_RETRY_TIMES = 30;
    constexpr uint32_t SEND_ADDNEWJOB_RETRY_INTERVAL = 10; // 10s delay
    static const uint32_t E_JOB_SERVICE_SUB_JOB_CNT_MAX = 1593987332;
    const int RFI_PREFIX_LENGTH = 6;
    const int OBS_REPORT_INTERVAL = 45;
    const char POSIX_SEPARATOR = '/';
    const char WIN_SEPARATOR = '\\';
    const string DIRECACHE_FILE_NAME = "dircache";
    const string FILECACHE_FILE_NAME_0 = "filecache_0";
    const string META_FILE_NAME_0 = "meta_file_0";
    const string XMETA_FILE_NAME_0 = "xmeta_file_0";
    const string META_FILE_COUNT_NAME = "metafile_count.txt";
}

shared_ptr<BuildIndexJob> ObjectStorageIndexJob::GetJobInfoBody()
{
    shared_ptr<BuildIndexJob> jobPtr = dynamic_pointer_cast<BuildIndexJob>(m_jobCommonInfo->GetJobInfo());
    return jobPtr;
}

EXTER_ATTACK int ObjectStorageIndexJob::PrerequisiteJob()
{
    m_indexPara = GetJobInfoBody();
    if (m_indexPara == nullptr) {
        ERRLOG("ObjectStorageIndexJob Prerequisite failed for indexPara is nullptr");
        ReportJob(SubJobStatus::FAILED);
        SetJobToFinish();
        return Module::FAILED;
    }
    INFOLOG("Enter ObjectStorageIndexJob PrerequisiteJob, %s", m_indexPara->jobId.c_str());
    int ret = PrerequisiteJobInner();
    SetJobToFinish();
    INFOLOG("Leave ObjectStorageIndexJob PrerequisiteJob, %s", m_indexPara->jobId.c_str());
    return ret;
}

EXTER_ATTACK int ObjectStorageIndexJob::GenerateSubJob()
{
    m_indexPara = GetJobInfoBody();
    if (m_indexPara == nullptr) {
        ERRLOG("ObjectStorageIndexJob generate subjob failed for indexpara is nullptr");
        ReportJob(SubJobStatus::FAILED);
        SetJobToFinish();
        return Module::FAILED;
    }
    INFOLOG("Enter ObjectStorageIndexJob GenerateSubJob, %s", m_indexPara->jobId.c_str());
    int ret = GenerateSubJobInner();
    SetJobToFinish();
    INFOLOG("Leave ObjectStorageIndexJob GenerateSubJob, %s", m_indexPara->jobId.c_str());
    return ret;
}

EXTER_ATTACK int ObjectStorageIndexJob::ExecuteSubJob()
{
    m_indexPara = GetJobInfoBody();
    if (m_indexPara == nullptr ||
        m_subJobInfo == nullptr) {
        ERRLOG("ObjectStorageIndexJob execute subjob failed for indexPara is nullptr or subjob info is nullptr");
        ReportJob(SubJobStatus::FAILED);
        SetJobToFinish();
        return Module::FAILED;
    }
    INFOLOG("Enter ObjectStorageIndexJob ExecuteSubJob, %s", m_indexPara->jobId.c_str());
    int ret = ExecuteSubJobInner();
    SetJobToFinish();
    INFOLOG("Leave ObjectStorageIndexJob ExecuteSubJob, %s", m_indexPara->jobId.c_str());
    return ret;
}

EXTER_ATTACK int ObjectStorageIndexJob::PostJob()
{
    ReportJob(SubJobStatus::COMPLETED);
    SetJobToFinish();
    return Module::SUCCESS;
}

int ObjectStorageIndexJob::PrerequisiteJobInner()
{
    ReportJob(SubJobStatus::COMPLETED);
    return Module::SUCCESS;
}

int ObjectStorageIndexJob::GenerateSubJobInner()
{
    SubJob subJob {};
    subJob.__set_jobId(m_indexPara->jobId);
    subJob.__set_jobType(SubJobType::BUSINESS_SUB_JOB);
    subJob.__set_jobName("ObjectStorageIndexJob");
    subJob.__set_policy(ExecutePolicy::LOCAL_NODE);
    vector<SubJob> vec {};
    vec.push_back(subJob);

    ActionResult ret {};
    int retryTimes = SEND_ADDNEWJOB_RETRY_TIMES;
    while (retryTimes > 0) {
        JobService::AddNewJob(ret, vec);
        if (ret.code == Module::SUCCESS) {
            break;
        }
        Module::SleepFor(std::chrono::seconds(SEND_ADDNEWJOB_RETRY_INTERVAL));
        // 重试阶段上报任务状态为Running
        ReportJob(SubJobStatus::RUNNING);
        if (ret.bodyErr != E_JOB_SERVICE_SUB_JOB_CNT_MAX) {
            WARNLOG("AddNewJob failed, jobId: %s, code: %d, bodyErr: %d", m_jobId.c_str(), ret.code, ret.bodyErr);
            --retryTimes;
            continue;
        }
        WARNLOG("AddNewJob failed, Sub job count of main task: %s has reached max, will try again", m_jobId.c_str());
    }
    if (ret.code != Module::SUCCESS) {
        ERRLOG("AddNewJob timeout 5 min, jobId: %s", m_jobId.c_str());
        return Module::FAILED;
    }
    SubJobDetails subJobDetails {};
    subJobDetails.__set_jobId(m_indexPara->jobId);
    subJobDetails.__set_jobStatus(SubJobStatus::COMPLETED);
    string description = "Generate sub task for index task successfully";
    LogDetail logDetail {};
    vector<LogDetail> logDetails {};
    logDetail.__set_description(description);
    logDetails.push_back(logDetail);
    subJobDetails.__set_logDetail(logDetails);
    JobService::ReportJobDetails(ret, subJobDetails);
    return Module::SUCCESS;
}

void ObjectStorageIndexJob::ReportJob(SubJobStatus::type status)
{
    SubJobDetails subJobDetails;
    LogDetail logDetail{};
    ActionResult result;
    std::vector<LogDetail> logDetailList;
    AddLogDetail(logDetail, "", JobLogLevel::TASK_LOG_INFO);
    REPORT_LOG2AGENT(subJobDetails, result, logDetailList, logDetail, 0, 0, status);
}

int ObjectStorageIndexJob::ExecuteSubJobInner()
{
    int ret = IdentifyRepos();
    if (ret != Module::SUCCESS) {
        ERRLOG("Bad Identify Repos");
        ReportJob(SubJobStatus::FAILED);
        return Module::FAILED;
    }

    if (m_indexType == OBSIndexJobType::OBS_INDEX_TYPE_FULL) {
        ret = ProcessFullObsIndex();
    } else {
        ret = ProcessIncObsIndex();
    }
    return ret;
}

int ObjectStorageIndexJob::IdentifyRepos()
{
    // 识别 cache , meta, data仓
    for (size_t i = 0; i < m_indexPara->copies.size(); i++) {
        BackupObjectInfosInCopy extendInfo {};
        if (!JsonHelper::JsonStringToStruct(m_indexPara->copies[i].extendInfo, extendInfo)) {
            ERRLOG("Object storage copy extend info is invalid");
            return Module::FAILED;
        }
        m_backupObjectInfosInCopy = std::make_shared<BackupObjectInfosInCopy>(extendInfo);
        for (auto repo : m_indexPara->copies[i].repositories) {
            if (IdentifyRepo(repo) != Module::SUCCESS) {
                return Module::FAILED;
            }
        }
    }
    // 识别 indexRepo
    for (auto repo : m_indexPara->repositories) {
        if (IdentifyRepo(repo) != Module::SUCCESS) {
            return Module::FAILED;
        }
    }

    m_indexType = m_preRepo != nullptr ? OBSIndexJobType::OBS_INDEX_TYPE_INC : OBSIndexJobType::OBS_INDEX_TYPE_FULL;

    if (m_curRepo == nullptr || m_cacheRepo == nullptr || m_indexRepo == nullptr) {
        ERRLOG("repo init not complete");
        return Module::FAILED;
    }
    return Module::SUCCESS;
}

int ObjectStorageIndexJob::IdentifyRepo(StorageRepository& repo)
{
    INFOLOG("repo type : %d", static_cast<int>(repo.repositoryType));
    if (repo.repositoryType == RepositoryDataType::type::DATA_REPOSITORY) {
        StorageRepositoryExtendInfo extendInfo {};
        if (!JsonHelper::JsonStringToStruct(repo.extendInfo, extendInfo)) {
            ERRLOG("Data storage repository extend info is invalid");
            return Module::FAILED;
        }
        if (extendInfo.isCurrentCopyRepo) {
            m_curRepo = std::make_shared<StorageRepository>(repo);
            m_curRepoExtendInfo = std::make_shared<StorageRepositoryExtendInfo>(extendInfo);
            DBGLOG("set cur repo complete");
        } else {
            m_preRepo = std::make_shared<StorageRepository>(repo);
            m_preRepoExtendInfo = std::make_shared<StorageRepositoryExtendInfo>(extendInfo);
            DBGLOG("set pre repo complete");
        }
    } else if (repo.repositoryType == RepositoryDataType::type::CACHE_REPOSITORY) {
        m_cacheRepo = std::make_shared<StorageRepository>(repo);
        DBGLOG("set cache repo complete");
    } else if (repo.repositoryType == RepositoryDataType::type::INDEX_REPOSITORY) {
        m_indexRepo = make_shared<StorageRepository>(repo);
        DBGLOG("set index repo complete");
    } else if (repo.repositoryType == RepositoryDataType::type::META_REPOSITORY) {
        m_metaRepo = make_shared<StorageRepository>(repo);
        StorageRepositoryExtendInfo extendInfo {};
        DBGLOG("extendInfo : %s", repo.extendInfo.c_str());
        if (!JsonHelper::JsonStringToStruct(repo.extendInfo, extendInfo)) {
            ERRLOG("Meta storage repository extend info is invalid.");
            return Module::FAILED;
        }
        if (extendInfo.isCurrentCopyRepo) {
            m_metaRepo = make_shared<StorageRepository>(repo);
            DBGLOG("set cur meta repo complete!");
        } else {
            m_preMetaRepo = make_shared<StorageRepository>(repo);
            DBGLOG("set pre meta repo complete!");
        }
    }
    if (m_metaRepo != nullptr && m_metaRepo->path[0].find("--checkpoint=") != string::npos) {
        ERRLOG("tar is unsafe, because path contains checkpoint=1");
        return Module::FAILED;
    }
    return Module::SUCCESS;
}

int ObjectStorageIndexJob::GenerateAllBucketsFullRfiInPath()
{
    DBGLOG("OBS GenerateAllBucketsFullRfiInPath begin");
    string workDir = m_cacheRepo->path[0] + dir_sep + META + dir_sep + LATEST;
    for (size_t i = 0; i < m_backupObjectInfosInCopy->objectInfos.size(); i++) {
        BackupObjectInfo objectInfo = m_backupObjectInfosInCopy->objectInfos[i];
        ObjectStorageBackupSubJob subJob;
        subJob.prefixInfo = objectInfo.prefixInfo;
        vector<PrefixInfo> prefixInfo = subJob.GetFlatPrefixInfos();
        for (size_t j = 0; j < prefixInfo.size(); j++) {
            PrefixInfo prefix = prefixInfo[j];
            string bucketPath = StandardPath(workDir + GetScanGenFileRelativeDir(prefix));
            m_isLastScan = (i == (m_backupObjectInfosInCopy->objectInfos.size() - 1))
                            && (j == (prefixInfo.size() - 1));
            if (SUCCESS != GenerateFullRfiInPath(bucketPath, false)) {
                return Module::FAILED;
            }
        }
    }
    DBGLOG("OBS GenerateAllBucketsFullRfiInPath sucess");
    return Module::SUCCESS;
}

int ObjectStorageIndexJob::ProcessFullObsIndex()
{
    if (!CheckAllBucketsDcacheExist(m_metaRepo->path[0] + dir_sep + METAFILE_PARENT_DIR)) {
        ERRLOG("dcache doesn't exist");
        ReportJob(SubJobStatus::FAILED);
        return Module::FAILED;
    }
    // unzip and prepare latest and previous dir
    string metaFilePath = m_metaRepo->path[0] + dir_sep + METAFILE_PARENT_DIR;
    string prevMetaPath = "";
    string curMetaPath = metaFilePath;
    // prepare里解压缩， 主线程上报
    m_isPreparing = true;
    auto prepareFuture = std::async(std::launch::async, &ObjectStorageIndexJob::PrepareForGenrateRfi,
                                    this, prevMetaPath, curMetaPath);
    time_t lastReportTime = GetCurrentTimeInSeconds();
    while (m_isPreparing) {
        Module::SleepFor(std::chrono::seconds(1));  // 暂停1秒
        time_t currentTime = GetCurrentTimeInSeconds();
        if ((currentTime - lastReportTime) <= OBS_REPORT_INTERVAL) {
            continue;
        }
        lastReportTime = currentTime;
        ReportJob(SubJobStatus::RUNNING);
    }
    prepareFuture.wait();
    DBGLOG("Finish prepare %s, %s", prevMetaPath.c_str(), curMetaPath.c_str());

    if (GenerateAllBucketsFullRfiInPath() != SUCCESS) {
        ReportJob(SubJobStatus::FAILED);
        return Module::FAILED;
    }
    return Module::SUCCESS;
}

int ObjectStorageIndexJob::ProcessIncObsIndex()
{
    DBGLOG("Enter ProcessIncObsIndex,preMetaPath:%s", m_preMetaRepo->path[0].c_str());
    // 检查dcache和fcache是否存在
    std::string preMetaFilePath = m_preMetaRepo->path[0] + dir_sep + METAFILE_PARENT_DIR;
    std::string metaFilePath = m_metaRepo->path[0] + dir_sep + METAFILE_PARENT_DIR;
    if (!CheckAllBucketsDcacheExist(metaFilePath)) {
        ERRLOG("dcache doesn't exist");
        ReportJob(SubJobStatus::FAILED);
        return Module::FAILED;
    }
    m_isPreparing= true;
    std::thread prepareThread(&ObjectStorageIndexJob::PrepareForGenrateRfi, this, preMetaFilePath, metaFilePath);
    time_t lastReportTime = GetCurrentTimeInSeconds();
    while (m_isPreparing) {
        Module::SleepFor(std::chrono::seconds(1));  // 暂停1秒
        if ((GetCurrentTimeInSeconds() - lastReportTime) <= REPORT_INTERVAL) {
            continue;
        }
        lastReportTime = GetCurrentTimeInSeconds();
        ReportJob(SubJobStatus::RUNNING);
    }
    prepareThread.join();
    DBGLOG("Finish prepare %s, %s", preMetaFilePath.c_str(), metaFilePath.c_str());
    string workDir = m_cacheRepo->path[0] + dir_sep + META + LATEST;
    vector<string> curDirList;
    GetBucketPath(workDir, curDirList);
    for (size_t i = 0; i < curDirList.size(); i++) {
        DBGLOG("curDirList: %s", curDirList[i].c_str());
    }
    workDir = m_cacheRepo->path[0] + dir_sep + META + PREVIOUS;
    vector<string> prevDirList;
    GetBucketPath(workDir, prevDirList);
    for (size_t i = 0; i < prevDirList.size(); i++) {
        DBGLOG("prevDirList: %s", prevDirList[i].c_str());
    }
    // 先排序，同名的做增量， 不同名的做全增、全减
    sort(curDirList.begin(), curDirList.end());
    sort(prevDirList.begin(), prevDirList.end());
    return ProcessIncHostIndexForPrefix(curDirList, prevDirList);
}

int ObjectStorageIndexJob::ProcessIncHostIndexForPrefix(const std::vector<string>& curDirList,
    const vector<string>& prevDirList)
{
    std::queue<string> curQueue;
    std::queue<string> prevQueue;
    for (auto path : curDirList) {
        curQueue.push(path);
    }
    for (auto path : prevDirList) {
        prevQueue.push(path);
    }
    while (!curQueue.empty() && !prevQueue.empty()) {
        string curPath = curQueue.front();
        string prevPath = prevQueue.front();
        INFOLOG("Compare bucket path name : %s, %s", curPath.c_str(), prevPath.c_str());
        if (curPath == prevPath) {
            curQueue.pop();
            prevQueue.pop();
            CheckIsLastScan(curQueue, prevQueue);
            int ret = GenerateIncRfiInPath(prevPath, curPath);
            if (ret != SUCCESS) {
                ReportJob(SubJobStatus::FAILED);
                return FAILED;
            }
        } else if (curPath > prevPath) {
            // 如果prev是空，应该走进这个分支， curQueue出队
            curQueue.pop();
            CheckIsLastScan(curQueue, prevQueue);
            string curMetafilePath = m_cacheRepo->path[0] + dir_sep + META + LATEST + dir_sep + curPath;
            int ret = GenerateFullRfiInPath(curMetafilePath, false);
            if (ret != SUCCESS) {
                ReportJob(SubJobStatus::FAILED);
                return Module::FAILED;
            }
        } else if (curPath < prevPath) {
            // 如果cur是空，应该走进这个分支， prevQueue出队
            prevQueue.pop();
            CheckIsLastScan(curQueue, prevQueue);
            string preMetafilePath = m_cacheRepo->path[0] + dir_sep + META + PREVIOUS + dir_sep + prevPath;
            int ret = GenerateFullRfiInPath(preMetafilePath, true);
            if (ret != SUCCESS) {
                ReportJob(SubJobStatus::FAILED);
                return Module::FAILED;
            }
        }
    }
    int ret = ProcessIncHostIndexForRemainPrefix(curQueue, prevQueue);
    if (ret != SUCCESS) {
        ReportJob(SubJobStatus::FAILED);
        return Module::FAILED;
    }
    return Module::SUCCESS;
}

int ObjectStorageIndexJob::ProcessIncHostIndexForRemainPrefix(std::queue<string>& curQueue,
    std::queue<string>& prevQueue)
{
    INFOLOG("Enter ProcessIncHostIndexForRemainPrefix: %d, %d", curQueue.size(), prevQueue.size());
    string workDir = m_cacheRepo->path[0] + dir_sep + META + PREVIOUS;
    while (!prevQueue.empty()) {
        string prevPath = prevQueue.front();
        prevQueue.pop();
        CheckIsLastScan(curQueue, prevQueue);
        string preMetafilePath = workDir + dir_sep + prevPath;
        int ret = GenerateFullRfiInPath(preMetafilePath, true);
        if (ret != SUCCESS) {
            ReportJob(SubJobStatus::FAILED);
            return Module::FAILED;
        }
    }

    workDir = m_cacheRepo->path[0] + dir_sep + META + LATEST;
    while (!curQueue.empty()) {
        string curPath = curQueue.front();
        curQueue.pop();
        CheckIsLastScan(curQueue, prevQueue);
        string curMetafilePath = workDir + dir_sep + curPath;
        int ret = GenerateFullRfiInPath(curMetafilePath, false);
        if (ret != SUCCESS) {
            ReportJob(SubJobStatus::FAILED);
            return Module::FAILED;
        }
    }
    return SUCCESS;
}

int ObjectStorageIndexJob::GenerateIncRfiInPath(const string& prevPath, const string& curPath)
{
    string workDir = m_cacheRepo->path[0] + dir_sep + META + PREVIOUS;
    string preMetafilePath = workDir + dir_sep + prevPath;
    workDir = m_cacheRepo->path[0] + dir_sep + META + LATEST;
    string curMetafilePath = workDir + dir_sep + curPath;
    INFOLOG("GenerateIncRfiInPath: %s, %s", preMetafilePath.c_str(), curMetafilePath.c_str());
    FillScanConfigForGenerateRfi(preMetafilePath, curMetafilePath, m_isLastScan, false);
    // scan and monitor
    if (!StartScanner()) {
        if (m_scanner != nullptr) {
            m_scanner->Destroy();
        }
        ERRLOG("Start scanner failed!");
        return FAILED;
    }

    SCANNER_STATUS ret1 = MonitorScanner();
    if (static_cast<int>(ret1) < 0) {
        ERRLOG("Scan Failed! %d", static_cast<int>(ret1));
        if (m_scanner != nullptr) {
            m_scanner->Destroy();
            m_scanner.reset();
        }
        return FAILED;
    }
    if (m_scanner != nullptr) {
        m_scanner->Destroy();
        m_scanner.reset();
    }
    return SUCCESS;
}

void ObjectStorageIndexJob::CheckIsLastScan(const std::queue<string>& curQueue,
    const std::queue<string>& prevQueue)
{
    if (curQueue.empty() && prevQueue.empty()) {
        m_isLastScan = true;
    }
}

bool ObjectStorageIndexJob::CheckAllBucketsDcacheExist(string metaFilePath)
{
    DBGLOG("OBS CheckAllBucketsDcacheExist");
    for (size_t i = 0; i < m_backupObjectInfosInCopy->objectInfos.size(); i++) {
        BackupObjectInfo objectInfo = m_backupObjectInfosInCopy->objectInfos[i];
        ObjectStorageBackupSubJob subJob;
        subJob.prefixInfo = objectInfo.prefixInfo;
        for (const auto& prefix : subJob.GetFlatPrefixInfos()) {
            string bucketPath = metaFilePath + GetScanGenFileRelativeDir(prefix);
            if (!CheckDcacheExist(bucketPath)) {
                return false;
            }
        }
    }
    DBGLOG("OBS CheckAllBucketsDcacheExist is OK");
    return true;
}

bool ObjectStorageIndexJob::CheckDcacheExist(string metaFilePath) const
{
    DBGLOG("CheckDcacheExist %s", metaFilePath.c_str());
    std::string metaFile = metaFilePath + "/meta_file_0";
    if (OBSPlugin::IsFileExist(metaFile)) {
        HCP_Log(INFO, MODULE) << "Check meta end." << HCPENDLOG;
        return true;
    }

    string dirCacheZipFileName = metaFilePath + "/metafile_DIRCACHE.gz";
    string fCacheZipFileName = metaFilePath + "/metafile_FILECACHE.gz";
    string metaZipFilename  = metaFilePath + "/metafile_META.gz";
    string xmetaZipFileName = metaFilePath + "/metafile_XMETA.gz";

    if (IsFileExist(dirCacheZipFileName) && IsFileExist(fCacheZipFileName) &&
        IsFileExist(metaZipFilename) && IsFileExist(xmetaZipFileName)) {
        return true;
    }
    ERRLOG("CheckDcacheExist: metafiles not exist in path %s", metaFilePath.c_str());
    return false;
}

bool ObjectStorageIndexJob::UnzipCurMetafileToWorkDir(const string& bucketPath)
{
    string execCmd;
    string workDir = StandardPath(m_cacheRepo->path[0] + dir_sep + META + dir_sep + LATEST + dir_sep + bucketPath);
    string rfiDir = StandardPath(m_cacheRepo->path[0] + dir_sep + RFI + dir_sep + bucketPath);
    DBGLOG("Unzip curMetafile,now create workDir: %s, rfiDir: %s", workDir.c_str(), rfiDir.c_str());
    if (!OBSPlugin::RecurseCreateDirectory(workDir)) {
        ERRLOG("Create workDir failed,workDir: %s", workDir.c_str());
        return false;
    }
    if (!OBSPlugin::RecurseCreateDirectory(rfiDir)) {
        ERRLOG("Create rfiDir failed,rfiDir: %s", rfiDir.c_str());
        return false;
    }

    string dirMetaPath = m_metaRepo->path[0] + dir_sep + METAFILE_PARENT_DIR + bucketPath;
    std::string metaFile = StandardPath(dirMetaPath + "/meta_file_0");
    if (OBSPlugin::IsFileExist(metaFile)) {
        HCP_Log(INFO, MODULE) << "Copy meta data to dir previous." << HCPENDLOG;
        bool isSuccess = CopyUnCompressMeta(dirMetaPath, workDir) == Module::SUCCESS ? true : false;
        return isSuccess;
    }

    string dirCacheZipFileName = StandardPath(dirMetaPath + "/metafile_DIRCACHE.gz");
    string fCacheZipFileName = StandardPath(dirMetaPath + "/metafile_FILECACHE.gz");
    string metaZipFilename  = StandardPath(dirMetaPath + "/metafile_META.gz");
    string xmetaZipFileName = StandardPath(dirMetaPath + "/metafile_XMETA.gz");
    execCmd = PrepareUnZipCommand(workDir, dirCacheZipFileName, fCacheZipFileName, metaZipFilename,
        xmetaZipFileName);

    DBGLOG("Unzip curMetafile to workdir, unzip cmd: %s", execCmd.c_str());
    return CheckUnzipMetafileSucceed(execCmd, workDir);
}

bool ObjectStorageIndexJob::UnzipPreMetafileToWorkDir(const string& bucketPath)
{
    string workDir = m_cacheRepo->path[0] + dir_sep + META + PREVIOUS + dir_sep + bucketPath;
    if (!OBSPlugin::RecurseCreateDirectory(workDir)) {
        ERRLOG("Create workDir failed,workDir: %s", workDir.c_str());
        return false;
    }
    string preMetaPath = m_preMetaRepo->path[0] + dir_sep + METAFILE_PARENT_DIR + dir_sep + bucketPath;
    std::string metaFile = StandardPath(preMetaPath + "/meta_file_0");
    if (OBSPlugin::IsFileExist(metaFile)) {
        HCP_Log(INFO, MODULE) << "Copy meta data to dir previous." << HCPENDLOG;
        bool isSuccess = CopyUnCompressMeta(preMetaPath, workDir) == Module::SUCCESS ? true : false;
        return isSuccess;
    }
    string dirCacheZipFileName = StandardPath(preMetaPath + "/metafile_DIRCACHE.gz");
    string fCacheZipFileName = StandardPath(preMetaPath + "/metafile_FILECACHE.gz");
    string metaZipFilename  = StandardPath(preMetaPath + "/metafile_META.gz");
    string xmetaZipFileName = StandardPath(preMetaPath + "/metafile_XMETA.gz");
    string execCmd = PrepareUnZipCommand(workDir, dirCacheZipFileName, fCacheZipFileName, metaZipFilename,
        xmetaZipFileName);
    DBGLOG("Unzip preMetaPath to workdir, unzip cmd: %s", execCmd.c_str());
    return CheckUnzipMetafileSucceed(execCmd, workDir);
}

void ObjectStorageIndexJob::PrepareForGenrateRfi(string preMetaFilePath, string curMetafilepath)
{
    DBGLOG("Enter PrepareForGenrateRfi, preMetaFilePath: %s, curMetafilepath: %s",
        preMetaFilePath.c_str(), curMetafilepath.c_str());

    for (size_t i = 0; i < m_backupObjectInfosInCopy->objectInfos.size(); i++) {
        BackupObjectInfo objectInfo = m_backupObjectInfosInCopy->objectInfos[i];
        ObjectStorageBackupSubJob subJob;
        subJob.prefixInfo = objectInfo.prefixInfo;
        for (const auto& prefix : subJob.GetFlatPrefixInfos()) {
            string bucketPath = GetScanGenFileRelativeDir(prefix);
            if (!UnzipCurMetafileToWorkDir(bucketPath)) {
                m_isPreparing = false;
                ReportJob(SubJobStatus::FAILED);
                return;
            }
        }
    }

    if (preMetaFilePath.empty()) {
        m_isPreparing = false;
        DBGLOG("PrepareForGenrateRfi sucess, set m_isPreparing to false");
        return;
    }
    // 上一个副本的前缀可能发生变化, 根据上一个副本路径获取所有的前缀路径
    vector<string> bucketPathList;
    GetBucketPath(preMetaFilePath, bucketPathList);
    if (bucketPathList.size() == 0) {
        m_isPreparing = false;
        ReportJob(SubJobStatus::FAILED);
        ERRLOG("PrepareForGenrateRfi failed, bucket path is empty");
        return;
    }
    for (const auto& bucketPath : bucketPathList) {
        if (!UnzipPreMetafileToWorkDir(bucketPath)) {
            m_isPreparing = false;
            ReportJob(SubJobStatus::FAILED);
            return;
        }
    }
    m_isPreparing = false;
}

void ObjectStorageIndexJob::GetBucketPath(const std::string& metaFilePath, std::vector<std::string>& bucketPathList)
{
    vector<string> bucketNameList;
    GetDirListInDirectory(metaFilePath, bucketNameList);
    DBGLOG("GetBucketPath,metaFilePath: %s,bucketName size:%d", metaFilePath.c_str(), bucketNameList.size());
    vector<string> prefixList;
    for (const auto& bucketName : bucketNameList) {
        string prefixPath = metaFilePath + dir_sep + bucketName;
        GetDirListInDirectory(prefixPath, prefixList);
        for (const auto& prefix : prefixList) {
            bucketPathList.emplace_back(bucketName + dir_sep + prefix);
        }
        prefixList.clear();
    }
}

int ObjectStorageIndexJob::GenerateFullRfiInPath(const string& path, bool isPre)
{
    INFOLOG("Enter GenerateFullRfiInPath: %s, %d", path.c_str(), isPre);
    // fill scan config
    FillScanConfigForGenerateRfi("", path, m_isLastScan, isPre);
    // scan and monitor
    if (!StartScanner()) {
        if (m_scanner != nullptr) {
            m_scanner->Destroy();
        }
        ERRLOG("Start scanner failed!");
        return FAILED;
    }

    SCANNER_STATUS ret1 = MonitorScanner();
    if (static_cast<int>(ret1) < 0) {
        ERRLOG("Scan Failed! %d", static_cast<int>(ret1));
        if (m_scanner != nullptr) {
            m_scanner->Destroy();
            m_scanner.reset();
        }
        return FAILED;
    }

    if (m_scanner != nullptr) {
        m_scanner->Destroy();
        m_scanner.reset();
    }
    return SUCCESS;
}

bool ObjectStorageIndexJob::StartScanner()
{
    DBGLOG("Enter StartScanner");
    m_scanner = ScanMgr::CreateScanInst(m_scanConfig);
    if (!m_scanner || m_scanner->Start() != SCANNER_STATUS::SUCCESS) {
        ERRLOG("Start scanner instance failed!");
        return false;
    }
    DBGLOG("leave StartScanner;");
    return true;
}

void ObjectStorageIndexJob::UnzipMetafileToCurPathAndRemoveAsync(const string& path, promise<int>& promiseObj)
{
    INFOLOG("Enter UnzipMetafileToCurPathAndRemoveAsync: %s", path.c_str());
    string parentDir = GetPathName(path);
    string cmd = "tar -zxf " + path + " -C " + parentDir;
    vector<string> output;
    vector<string> errOutput;
    int ret = runShellCmdWithOutput(INFO, MODULE, 0, cmd, {}, output, errOutput);
    INFOLOG("unzip cmd: %s", cmd.c_str());
    if (ret != 0) {
        ERRLOG("unzip failed! %d", ret);
        for (auto msg : errOutput) {
            ERRLOG("errmsg : %s", msg.c_str());
        }
        m_isPreparing = false;
        promiseObj.set_value(FAILED);
        return;
    }

    RemoveFile(path);
    INFOLOG("remove file : %s", path.c_str());
    m_isPreparing = false;
    promiseObj.set_value(SUCCESS);
    return;
}

void ObjectStorageIndexJob::FillScanConfigForGenerateRfi(const string& prevDcachePath,
    const string& curDcachePath, bool isLastScan, bool isPre)
{
    INFOLOG("Enter FillScanConfig, prevDcachePath: %s, curDcachePath: %s",
            prevDcachePath.c_str(), curDcachePath.c_str());
    m_scanConfig.jobId = m_indexPara->jobId;
    m_scanConfig.subJobId = m_subJobInfo->subJobId;
    m_scanConfig.copyId = m_curRepoExtendInfo->copyId;
    m_scanConfig.scanType = ScanJobType::RFI_GEN;
    m_scanConfig.scanIO = IOEngine::DEFAULT;
    m_scanConfig.lastBackupTime = 0;
    m_scanConfig.usrData = (void*)this;
    m_scanConfig.isPre = isPre;
    m_scanConfig.isLastScan = isLastScan;
    if (GetConfigStrKey(DME_OBS_CONFIG_SECTION, "KEEP_RFI_IN_CACHE_REPO") == "1") {
        INFOLOG("FillScanConfig set to keep rfifile, jobId %s", m_indexPara->jobId.c_str());
        m_scanConfig.keepRfiFile = true;
    }

    /* config meta path */
    m_scanConfig.metaPath = StandardPath(m_cacheRepo->path[0] + dir_sep + META);
    m_scanConfig.metaPathForCtrlFiles = StandardPath(m_cacheRepo->path[0] + dir_sep + RFI);
    m_scanConfig.curDcachePath = curDcachePath;
    m_scanConfig.prevDcachePath = prevDcachePath;
    m_scanConfig.indexPath = m_indexRepo->path[0];
    m_scanConfig.generatorIsFull = true;
    m_scanConfig.maxOpendirReqCount = MAX_OPEN_DIR_REQ_COUNT;
    m_scanConfig.generatorIsFull = prevDcachePath == "";

    // /* 记录线程数 */
    m_scanConfig.maxCommonServiceInstance = 1;
    m_scanConfig.scanCtrlMaxDataSize = to_string(ONE_GB);
    m_scanConfig.scanCtrlMinDataSize = to_string(HALF_GB);
    m_scanConfig.scanCtrlFileTimeSec = SCAN_CTRL_FILE_TIMES_SEC;
    m_scanConfig.scanCtrlMaxEntriesFullBkup = SCAN_CTRL_MAX_ENTRIES_FULL_BACKUP;
    m_scanConfig.scanCtrlMaxEntriesIncBkup = SCAN_CTRL_MAX_ENTRIES_INCBKUP;
    m_scanConfig.scanCtrlMinEntriesFullBkup = SCAN_CTRL_MIN_ENTRIES_FULL_BKUP;
    m_scanConfig.scanCtrlMinEntriesIncBkup = SCAN_CTRL_MIN_ENTRIES_INC_BKUP;
    m_scanConfig.scanMetaFileSize = ONE_GB;
    m_scanConfig.maxWriteQueueSize = SCAN_CTRL_MAX_QUEUE_SIZE;
    m_scanConfig.scanResultCb = GeneratedCopyCtrlFileCb;
    m_scanConfig.scanHardlinkResultCb = GeneratedHardLinkCtrlFileCb;
    m_scanConfig.rfiCtrlCb = GenerateRfiCtrlFileCb;
    INFOLOG("EXIT FillScanConfig");
}

SCANNER_STATUS ObjectStorageIndexJob::MonitorScanner()
{
    INFOLOG("Enter MonitorScanner");
    SCANNER_STATUS status;
    do {
        status = m_scanner->GetStatus();
        if (status == SCANNER_STATUS::COMPLETED) {
            INFOLOG("Scanner complete!");
            break;
        }
        if (status == SCANNER_STATUS::ABORTED) {
            INFOLOG("Scanner aborted!");
            break;
        }
        if (static_cast<int>(status) < 0) {
            ERRLOG("Scan failed!");
            ReportJob(SubJobStatus::FAILED);
            break;
        }
        Module::SleepFor(std::chrono::seconds(SLEEP_TEN_SECONDS));
    } while (true);
    INFOLOG("Exit MonitorScanner");
    return status;
}

void ObjectStorageIndexJob::GeneratedCopyCtrlFileCb(void* /* usrData */, string ctrlFile)
{
    DBGLOG("GeneratedCopyCtrlFileCb: %s", ctrlFile.c_str());
}

void ObjectStorageIndexJob::GeneratedHardLinkCtrlFileCb(void* /* usrData */, string ctrlFile)
{
    DBGLOG("GenreateHardlinkCtrlFileCb: %s", ctrlFile.c_str());
}

void ObjectStorageIndexJob::GenerateRfiCtrlFileCb(void* /* usrData */, RfiCbStruct cbParam)
{
    INFOLOG("rfi cb : jobId - %s, subjobId - %s, copyId - %s, rfiFileName - %s, isComplete - %d, isFailed %d",
        cbParam.jobId.c_str(), cbParam.subJobId.c_str(), cbParam.copyId.c_str(), cbParam.rfiZipFileName.c_str(),
        cbParam.isComplete, cbParam.isFailed);
    
    // DEE need RFI zip file name to be like "./index_xxxxx.zip", need to convert backslash on windows
    std::string posixRfiZipFileName =  cbParam.rfiZipFileName;
    std::replace(posixRfiZipFileName.begin(), posixRfiZipFileName.end(), WIN_SEPARATOR, POSIX_SEPARATOR);
    
    ActionResult result;
    LogDetail logDetail;
    logDetail.__set_timestamp(std::chrono::duration_cast<std::chrono::milliseconds>(
            std::chrono::system_clock::now().time_since_epoch()).count());
    logDetail.__set_level(JobLogLevel::TASK_LOG_INFO);
    logDetail.__set_description("generate a rfi file success");
    std::vector<LogDetail> logDetailList;
    logDetailList.push_back(logDetail);
    SubJobDetails subJobDetails;
    subJobDetails.__set_jobId(cbParam.jobId);
    subJobDetails.__set_subJobId(cbParam.subJobId);
    subJobDetails.__set_logDetail(logDetailList);
    if (cbParam.isFailed) {
        subJobDetails.__set_jobStatus(SubJobStatus::FAILED);
        JobService::ReportJobDetails(result, subJobDetails);
        return;
    }
    if (cbParam.isComplete && cbParam.isLastScan) {
        subJobDetails.__set_progress(PROGRESS_COMPLETE);
        subJobDetails.__set_jobStatus(SubJobStatus::COMPLETED);
    } else {
        subJobDetails.__set_progress(0);
        subJobDetails.__set_jobStatus(SubJobStatus::RUNNING);
    }
    string extendInfo {};
    RfiGeneratationParam param;
    param.copyId = cbParam.copyId;
    param.rfiFiles.push_back(posixRfiZipFileName);
    JsonHelper::StructToJsonString(param, extendInfo);
    INFOLOG("Report RFI struct: %s", extendInfo.c_str());
    subJobDetails.__set_extendInfo(extendInfo);
    JobService::ReportJobDetails(result, subJobDetails);
    return;
}