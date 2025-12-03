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
#include "stub.h"
#include "secodeFuzz.h"
#include "gtest/gtest.h"
#include "gmock/gmock.h"
#include "gmock/gmock-actions.h"
#include "HetroRestoreJob.h"
#include "ScanMgr.h"
#include "PluginUtilities.h"

using ::testing::_;
using testing::AllOf;
using ::testing::AnyNumber;
using ::testing::AtLeast;
using testing::ByMove;
using testing::DoAll;
using ::testing::Eq;
using ::testing::Field;
using ::testing::Ge;
using ::testing::Gt;
using testing::InitGoogleMock;
using ::testing::Invoke;
using ::testing::Ne;
using ::testing::Return;
using ::testing::Sequence;
using ::testing::SetArgReferee;
using ::testing::SetArgumentPointee;
using ::testing::Throw;
using namespace std;

namespace {
    constexpr int NAS_SCANNER_THREAD_CNT = 32;
    constexpr int NAS_BACKUP_THREAD_CNT = 32;
}

class Scan_Test : public Scanner {
public:
    explicit Scan_Test(const ScanConfig& scanConfig);
    ~Scan_Test() {};

    SCANNER_STATUS Start() override;
    SCANNER_STATUS Abort()override;
    SCANNER_STATUS Destroy() override;
    SCANNER_STATUS Enqueue(const std::string& directory, const std::string& prefix = "", uint8_t filterFlag = 0) override;
    SCANNER_STATUS EnqueueV2(const std::string& directory) override;
    SCANNER_STATUS GetStatus() override;
    ScanStatistics GetStatistics() override;

protected:
    ScanConfig m_config;
};

Scan_Test::Scan_Test(const ScanConfig& scanConfig) : Scanner(scanConfig) {}
SCANNER_STATUS Scan_Test::Start() {
    return SCANNER_STATUS::SUCCESS;
}
SCANNER_STATUS Scan_Test::Abort() {
    return SCANNER_STATUS::SUCCESS;
}
SCANNER_STATUS Scan_Test::Destroy() {
    return SCANNER_STATUS::SUCCESS;
}
SCANNER_STATUS Scan_Test::Enqueue(const std::string& directory, const std::string& prefix, uint8_t filterFlag) {
    return SCANNER_STATUS::SUCCESS;
}
SCANNER_STATUS Scan_Test::EnqueueV2(const std::string& directory) {
    return SCANNER_STATUS::SUCCESS;
}
SCANNER_STATUS Scan_Test::GetStatus() {
    return SCANNER_STATUS::COMPLETED;
}
ScanStatistics Scan_Test::GetStatistics() {
    ScanStatistics scanStatistics;
    return scanStatistics;
}

static unique_ptr<Scanner> CreateScanInst_Stub (void* obj, ScanConfig scanConfig) {
    ScanConfig xx;
    return make_unique<Scan_Test>(xx);
}

class FuzzHetroRestore : public testing::Test {
public:
    void SetUp();
    void TearDown();
    void SetUpGenSubJobInfo();
    void TearDownGenSubJobInfo();
    void SetUpExecSubJobInfo();
    void TearDownExecSubJobInfo();
    static void SetUpTestCase();
    static void TearDownTestCase();
    std::unique_ptr<HetroRestoreJob> m_hetroRestoreJobObj;
    Stub stub;
};

static AppProtect::RestoreJob RestoreJobSetup()
{
   AppProtect::RestoreJob restoreJob;
    restoreJob.requestId = "reqId123";
    restoreJob.jobId = "jId123";
    restoreJob.jobParam.restoreType = AppProtect::RestoreJobType::NORMAL_RESTORE;
    restoreJob.jobParam.advanceParams = "xxx";
    string filterString;
    AppProtect::ResourceFilter fileFilter;
    fileFilter.filterBy = "Name";
    fileFilter.type = "File";
    fileFilter.mode = "INCLUDE";
    fileFilter.rule = "Fuzzy";
    filterString = "/a";
    fileFilter.values.push_back(filterString);
    AppProtect::ResourceFilter dirFilter;
    dirFilter.filterBy = "Name";
    dirFilter.type = "Dir";
    dirFilter.mode = "INCLUDE";
    dirFilter.rule = "Fuzzy";
    filterString = "/b";
    dirFilter.values.push_back(filterString);
    AppProtect::ResourceFilter formatFilter;
    formatFilter.filterBy = "Format";
    formatFilter.type = "File";
    formatFilter.mode = "INCLUDE";
    formatFilter.rule = "Exact";
    filterString = "1";
    formatFilter.values.push_back(filterString);
    filterString = "2";
    formatFilter.values.push_back(filterString);
    filterString = "3";
    formatFilter.values.push_back(filterString);
    filterString = "4";
    formatFilter.values.push_back(filterString);
    filterString = "5";
    formatFilter.values.push_back(filterString);
    filterString = "6";
    formatFilter.values.push_back(filterString);
    AppProtect::ResourceFilter dateFilter;
    dateFilter.filterBy = "ModifyTime";
    dateFilter.type = "File";
    dateFilter.mode = "INCLUDE";
    dateFilter.rule = "Exact";
    filterString = "1641839400533";
    dateFilter.values.push_back(filterString);
    filterString = "1641943800694";
    dateFilter.values.push_back(filterString);
    restoreJob.jobParam.filters.push_back(fileFilter);
    restoreJob.jobParam.filters.push_back(dirFilter);
    restoreJob.jobParam.filters.push_back(formatFilter);
    restoreJob.jobParam.filters.push_back(dateFilter);
    restoreJob.jobParam.advanceParams = "{\"small_file_aggregation\":\"0\",\"aggregate_level\":\"0\","
                                       "\"permissions_and_attributes\":\"1\"}";
    restoreJob.targetEnv.id = "peId123";
    restoreJob.targetEnv.name = "poName123";
    restoreJob.targetEnv.type = "Vendor";
    restoreJob.targetEnv.subType = "StorageOthers";
    restoreJob.targetEnv.endpoint = "10.28.12.144";
    restoreJob.targetEnv.port = 8080;
    restoreJob.targetEnv.extendInfo = "{\"snapConsistency\":\"0\",\"verifyStatus\":\"1\",\"wwn\":\"\"}";
    restoreJob.targetEnv.auth.extendInfo = "{\"fingerPrint\" : \"4928EBB6E58A3A395BC89317DD55B82F1B8C10E7\"}";
    restoreJob.targetObject.id = "poID123";
    restoreJob.targetObject.type = "storage";
    restoreJob.targetObject.subType = "NasShare";
    restoreJob.targetObject.name = "OceanstorFS";
    restoreJob.targetObject.auth.authType = AuthType::NO_AUTHENTICATION;
    restoreJob.targetObject.auth.authkey = "";
    restoreJob.targetObject.auth.authPwd = "";
    restoreJob.targetObject.extendInfo = "{\"authMode\":\"1\",\"filters\":\"\",\"ip\":\"10.28.12.144\""
                                         ",\"kerberosId\":\"0\",\"shareMode\":\"1\"}";
    Copy copy;
    string path = "/MetaFS/cache";
    HostAddress hostadd;
    hostadd.ip="10.28.12.144";
    StorageRepository cacheRepo;
    cacheRepo.repositoryType = RepositoryDataType::CACHE_REPOSITORY;
    cacheRepo.path.push_back(path);
    cacheRepo.remotePath = "/MetaFS/cache";
    cacheRepo.remoteHost.push_back(hostadd);
    cacheRepo.auth.authkey = "admin";
    cacheRepo.auth.authPwd = "Admin@123";
    cacheRepo.endpoint.ip = "10.28.12.144";
    cacheRepo.endpoint.port = 8088;
    StorageRepository dataRepo;
    dataRepo.repositoryType = RepositoryDataType::DATA_REPOSITORY;
    dataRepo.remotePath = "/BackupFS";
    dataRepo.path.push_back(dataRepo.remotePath);
    dataRepo.remoteHost.push_back(hostadd);
    dataRepo.auth.authkey = "admin";
    dataRepo.auth.authPwd = "Admin@123";
    dataRepo.endpoint.ip = "10.28.12.144";
    dataRepo.endpoint.port = 8088;
    StorageRepository metaRepo;
    metaRepo.repositoryType = RepositoryDataType::META_REPOSITORY;
    path = "/MetaFS/meta";
    metaRepo.path.push_back(path);
    metaRepo.remotePath = "/MetaFS/meta";
    metaRepo.remoteHost.push_back(hostadd);
    metaRepo.auth.authkey = "admin";
    metaRepo.auth.authPwd = "Admin@123";
    metaRepo.endpoint.ip = "10.28.12.144";
    metaRepo.endpoint.port = 8088;
    copy.repositories.push_back(cacheRepo);
    copy.repositories.push_back(dataRepo);
    copy.repositories.push_back(metaRepo);
    copy.extendInfo= "{\"isAggregation\":\"false\",\"metaPathSuffix\":\"0\",\"dataPathSuffix\":\"0\","
                           "\"small_file_aggregation\":\"128\",\"maxSizeToAggregate\":\"256\"}";
    restoreJob.copies.push_back(copy);
    restoreJob.extendInfo = "{\"auto_index\":\"false\",\"permissions_and_attributes\":\"0\",\"proxy_host_mode\":\"0\","
                           "\"small_file_aggregation\":\"0\"}";
    return restoreJob;
}

static bool ReportJobDetails_Stub_SUC(void *ob, SubJobDetails& jobInfo)
{
    return true;
}

static bool ReportJobDetails_Stub_FAIL(void *ob, SubJobDetails& jobInfo)
{
    return false;
}

static bool ReadBackupCopyFromFile_Stub_SUC(void *ob, std::string backupCopyPathFullPath, HetroLastCopyDetails &backupCopy)
{
    return true;
}

static void CheckCertThumbPrint_Stub_SUC(ActionResult& returnValue, const std::string& ip, const int32_t port, const std::string& thumbPrint)
{
    returnValue.code = MP_SUCCESS;
    return;
}

static bool IdentifyNasProtoVersionToUse_STUB_SUCC(uint64_t &errCode)
{
    errCode = MP_SUCCESS;
    return true;
}

static bool CreateGeneralResource_Stub_SUC(void *ob, std::string key, HetroNativeGeneral &generalInfo)
{
    return true;
}

static bool CreateScanStatsResource_Stub_SUC(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return true;
}

static bool CreateBackupStatsResource_Stub_SUC(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return true;
}

static bool LockResource_Stub_SUC(std::string key)
{
    return true;
}

static bool UnlockResource_Stub_SUC(std::string key)
{
    return true;
}

static bool GetGeneralResource_Stub_SUC(void *ob, std::string key, HetroNativeGeneral &generalInfo)
{
    return true;
}

static bool GetScanStatsResource_Stub_SUC(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return true;
}

static bool GetBackupStatsResource_Stub_SUC(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return true;
}

static bool UpdateGeneralResource_Stub_SUC(void *ob, std::string key, HetroNativeGeneral &generalInfo)
{
    return true;
}

static bool UpdateScanStatsResource_Stub_SUC(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return true;
}

static bool UpdateBackupResource_Stub_SUC(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return true;
}

static bool DeleteGeneralResource_Stub_SUC(void *ob, std::string key)
{
    return true;
}

static bool DeleteScanStatsResource_Stub_SUC(void *ob, std::string key)
{
    return true;
}

static bool DeleteBackupStatsResource_Stub_SUC(void *ob, std::string key)
{
    return true;
}

static bool CreateGeneralResource_Stub_FAIL(void *ob, std::string key, HetroNativeGeneral &generalInfo)
{
    return false;
}

static bool CreateScanStatsResource_Stub_FAIL(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return false;
}

static bool CreateBackupStatsResource_Stub_FAIL(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return false;
}

static bool GetGeneralResource_Stub_FAIL(void *ob, std::string key, HetroNativeGeneral &generalInfo)
{
    return false;
}

static bool GetScanStatsResource_Stub_FAIL(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return false;
}

static bool GetBackupStatsResource_Stub_FAIL(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return false;
}

static bool UpdateGeneralResource_Stub_FAIL(void *ob, std::string key, HetroNativeGeneral &generalInfo)
{
    return false;
}

static bool UpdateScanStatsResource_Stub_FAIL(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return false;
}

static bool UpdateBackupResource_Stub_FAIL(void *ob, std::string key, HetroNativeScanStatistics &scanStats)
{
    return false;
}

static bool DeleteGeneralResource_Stub_FAIL(void *ob, std::string key)
{
    return false;
}

static bool DeleteScanStatsResource_Stub_FAIL(void *ob, std::string key)
{
    return false;
}

static bool DeleteBackupStatsResource_Stub_FAIL(void *ob, std::string key)
{
    return false;
}

static shared_ptr<JobCommonInfo> GetJobInfo_Stub_correct_val(void *obj)
{
    AppProtect::RestoreJob restoreJob = RestoreJobSetup();
    std::shared_ptr<JobCommonInfo> jobInfo = make_shared<JobCommonInfo>(make_shared<RestoreJob>(restoreJob));
    return jobInfo;
}

static void CheckCertThumbPrint_Stub_correct_val(void *obj, ActionResult& returnValue, const std::string& ip,
    const int32_t port, const std::string& thumbPrint)
{
    returnValue.code = MP_SUCCESS;
    return;
}



static shared_ptr<JobCommonInfo> GetJobInfo_Stub_CIFS(void *obj)
{
    AppProtect::RestoreJob restoreJob = RestoreJobSetup();
    restoreJob.targetObject.extendInfo = "{\"authMode\":\"1\",\"filters\":\"\",\"ip\":\"10.28.12.144\""
                                         ",\"kerberosId\":\"0\",\"shareMode\":\"0\"}";
    std::shared_ptr<JobCommonInfo> jobInfo = make_shared<JobCommonInfo>(make_shared<RestoreJob>(restoreJob));
    return jobInfo;
}

static shared_ptr<JobCommonInfo> GetJobInfo_Stub_Incremental(void *obj)
{
    AppProtect::RestoreJob restoreJob = RestoreJobSetup();
    std::shared_ptr<JobCommonInfo> jobInfo = make_shared<JobCommonInfo>(make_shared<RestoreJob>(restoreJob));
    return jobInfo;
}


static int GetConfScanLibNfsOpenDirReqCnt_STUB(void *obj)
{
    return 4000;
}

static int GetConfBackupLibNfsFhCacheDisable_STUB(void *obj)
{
    return 0;
}

static int GetConfScanExtAclDirEnabled_STUB(void *obj)
{
    return 0;
}

static int GetConfScanExtAclFileEnabled_STUB(void *obj)
{
    return 0;
}

static int GetConfScanWriteTaskInstanceCnt_STUB(void *obj)
{
    return 1;
}

static int GetConfScanThreadPoolCnt_STUB(void *obj)
{
    return 32;
}

static int GetConfScanWriteTaskStartQueueSize_STUB(void *obj)
{
    return 1000;
}

static int GetConfScanWriteTaskStopQueueSize_STUB(void *obj)
{
    return 5000;
}

static int GetConfScanUseLastBackupTime_STUB(void *obj)
{
    return 1;
}

static int GetConfIsNasRestStub_STUB(void *obj)
{
    return 0;
}
static string GetConfScanCtrlMaxDataSize_STUB(void *obj)
{
    return "5368709120";
}
static int GetConfScanCtrlFileTimeSec_STUB(void *obj)
{
    return 5;
}
static int GetConfScanCtrlMaxEntriesFullBkup_STUB(void *obj)
{
    return 10000;
}
static int GetConfScanCtrlMaxEntriesIncBkup_STUB(void *obj)
{
    return 1000;
}
static int GetConfScanDefaultMetaFileSize_STUB(void *obj)
{
    return 1048576000;
}
static int GetConfScanLibnfsDirQPopSize_STUB(void *obj)
{
    return 20;
}
static int GetConfScanLibnfsReadDirQPopSize_STUB(void *obj)
{
    return 10;
}
static int GetConfScanMaxWriteQueueSize_STUB(void *obj)
{
    return 10000;
}

static int GetConfScanMinWriteQueueSize_STUB(void *obj)
{
    return 5000;
}

static bool InitJobInfo_STUB_FAIL(void *ob)
{
    return false;
}

static bool InitJobInfo_STUB_SUCC(void *ob)
{
    return true;
}

static bool StartScanner_STUB_Suc(void *ob)
{
    return true;
}

static void PushScanConfig_STUB(void *ob)
{
    return;
}

static bool WaitToStartScanner_STUB(void *ob)
{
    return true;
}

static void StubFunction_VOID(void *ob)
{}

static bool StubFunction_TRUE(void *ob)
{
    return true;
}

static bool MonitorScanner_STUB_Suc(void *ob, SCANNER_TASK_STATUS &scanTaskStatus,
    SubJobStatus::type &jobStatus, std::string &jobLogStr, int &jobProgress) 
{
    return true;
}

static void ReportJobDetails_Stub(void *ob, ActionResult& returnValue, const SubJobDetails& jobInfo)
{
    return;
}

static bool SnapshotNameResource_Stub(std::string key) {
    return true;
}

static bool CheckRemoteNasMount_Stub(std::string proto, std::string protoVersion,
    ProtectedNasShare &m_nasShare, std::string m_tempLocalMountPath)
{
    return true;
}

static bool CheckDataFsMount_Stub(std::string proto, std::string protoVersion,
    StorageRepository &m_dataFs, std::string m_dataFsSvcIp, ProtectedNasShare &m_nasShare)
{
    return true;
}
static void PrintFilterInfo_Stub()
{

}
static bool PrintJobInfo_Stub()
{
    return true;
}
static bool ReadBackupCopyFromFile_Stub(std::string metaFileFullPath, HetroLastCopyDetails &backupCopy)
{
    return true;
}
static int MountNas_Stub_SUC(PluginUtils::NasMountParams& param, std::string &outSelectedSvcIp)
{
    return Module::SUCCESS;
}

static int UnmountNas_Stub_SUC(std::string localPath)
{
    return Module::SUCCESS;
}
static bool UnzipDcachefiles_Stub()
{
    return true;
}

static bool RemoveDirectory_Stub(std::string path)
{
    return true;
}
static int GenerateSubJobInner_Stub()
{
    return Module::SUCCESS;
}
void FuzzHetroRestore::SetUp()
{
    m_hetroRestoreJobObj = std::make_unique<HetroRestoreJob>();
    SubJob subJob;
    subJob.__isset.subJobId = true;
    subJob.__set_jobId("sub_job_id");
    subJob.jobId = "jobId123";
    subJob.subJobId = "subJob123";
    subJob.jobName = "XYZ";
    subJob.jobPriority = 1;
    subJob.jobInfo = "{\"ControlFile\":\"\",\"SubTaskType\":1,\"Ext\":\"\"}";
    std::shared_ptr<SubJob> subJobptr = std::make_shared<SubJob>(subJob);
    m_hetroRestoreJobObj->SetSubJob(subJobptr);

    stub.set(ADDR(JobService, ReportJobDetails), ReportJobDetails_Stub);
    stub.set(ADDR(HetroCommonService, CreateGeneralResource), CreateGeneralResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, CreateScanStatsResource), CreateScanStatsResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, CreateBackupStatsResource), CreateBackupStatsResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, LockResource), LockResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, UnlockResource), UnlockResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, GetGeneralResource), GetGeneralResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, GetScanStatsResource), GetScanStatsResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, GetBackupStatsResource), GetBackupStatsResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, UpdateGeneralResource), UpdateGeneralResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, UpdateScanStatsResource), UpdateScanStatsResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, UpdateBackupStatsResource), UpdateBackupResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, DeleteGeneralResource), DeleteGeneralResource_Stub_SUC);

    stub.set(ADDR(HetroCommonService, DeleteScanStatsResource), DeleteScanStatsResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, DeleteBackupStatsResource), DeleteBackupStatsResource_Stub_SUC);
    stub.set(ADDR(HetroCommonService, ReadBackupCopyFromFile), ReadBackupCopyFromFile_Stub);
    stub.set(ADDR(ScanMgr, CreateScanInst), CreateScanInst_Stub);
    stub.set(ADDR(SecurityService, CheckCertThumbPrint), CheckCertThumbPrint_Stub_correct_val);
    stub.set(ADDR(PluginUtils, MountNFS), MountNas_Stub_SUC);
    stub.set(ADDR(PluginUtils, UnmountNas), UnmountNas_Stub_SUC);
    stub.set(ADDR(PluginUtils, RemoveDirectory), RemoveDirectory_Stub);
    stub.set(ADDR(HetroRestoreJob, UnzipDcachefiles), UnzipDcachefiles_Stub);
    //stub.set(ADDR(HetroRestoreJob, GenerateSubJobInner), GenerateSubJobInner_Stub);
    m_hetroRestoreJobObj->m_cacheFsPath = "/MetaFS";
}

void FuzzHetroRestore::TearDown()
{
    stub.reset(ADDR(JobService, ReportJobDetails));
    stub.reset(ADDR(HetroCommonService, CreateGeneralResource));
    stub.reset(ADDR(HetroCommonService, CreateScanStatsResource));
    stub.reset(ADDR(HetroCommonService, CreateBackupStatsResource));
    stub.reset(ADDR(HetroCommonService, LockResource));
    stub.reset(ADDR(HetroCommonService, UnlockResource));
    stub.reset(ADDR(HetroCommonService, GetGeneralResource));
    stub.reset(ADDR(HetroCommonService, GetScanStatsResource));
    stub.reset(ADDR(HetroCommonService, GetBackupStatsResource));
    stub.reset(ADDR(HetroCommonService, UpdateGeneralResource));
    stub.reset(ADDR(HetroCommonService, UpdateScanStatsResource));
    stub.reset(ADDR(HetroCommonService, UpdateBackupStatsResource));
    stub.reset(ADDR(HetroCommonService, DeleteGeneralResource));
    stub.reset(ADDR(HetroCommonService, DeleteScanStatsResource));
    stub.reset(ADDR(HetroCommonService, DeleteBackupStatsResource));
    stub.reset(ADDR(ScanMgr, CreateScanInst));
    stub.reset(ADDR(HetroCommonService, ReadBackupCopyFromFile));
    // stub.reset(ADDR(SecurityService, CheckCertThumbPrint));
    // stub.reset(ADDR(BasicJob, GetJobInfo));
  
}

void FuzzHetroRestore::SetUpTestCase()
{
}

void FuzzHetroRestore::TearDownTestCase()
{
}

static bool UpdateScanStatsResource_Stub(std::string key, HetroNativeScanStatistics &scanStats)
{
    return true;
}

static void PrintSubJobInfo_Stub(std::shared_ptr<SubJob> &m_subJobInfo)
{
    return;
}

TEST_F(FuzzHetroRestore, PrerequisiteJob)
{
    AppProtect::RestoreJob restoreJob = RestoreJobSetup();
    std::shared_ptr<JobCommonInfo> jobInfo = make_shared<JobCommonInfo>(make_shared<RestoreJob>(restoreJob));
    m_hetroRestoreJobObj->m_jobCommonInfo = jobInfo;
    m_hetroRestoreJobObj->GetRestoreJobInfo();
    DT_FUZZ_START(0, 100000,(char*)"FuzzHetroRestore_PrerequisiteJob" ,0)
    {
        char *remotePath = DT_SetGetString(&g_Element[0], 24, 1000 ,(char *)"/tmp/MetaFS/local/cache");
        m_hetroRestoreJobObj->m_restoreJobPtr->copies[0].repositories[0].remotePath = remotePath;
        char *authKey = DT_SetGetString(&g_Element[1],13, 10000,(char *)"cifs_ad_user");
        m_hetroRestoreJobObj->m_restoreJobPtr->targetObject.auth.authkey = authKey;
        EXPECT_EQ(m_hetroRestoreJobObj->PrerequisiteJob(), Module::SUCCESS);
    }
    DT_FUZZ_END()
    return;
}

TEST_F(FuzzHetroRestore, GenerateSubJob)
{
    AppProtect::RestoreJob restoreJob = RestoreJobSetup();
    std::shared_ptr<JobCommonInfo> jobInfo = make_shared<JobCommonInfo>(make_shared<RestoreJob>(restoreJob));
    m_hetroRestoreJobObj->m_jobCommonInfo = jobInfo;
    m_hetroRestoreJobObj->GetRestoreJobInfo();
    DT_FUZZ_START(0, 100000,(char*)"FuzzHetroRestore_GenerateSubJob" ,0)
    {
        char *targetName = DT_SetGetString(&g_Element[0], 4, 100 ,(char *)"123");
        m_hetroRestoreJobObj->m_restoreJobPtr->targetObject.name = targetName;
        EXPECT_EQ(m_hetroRestoreJobObj->GenerateSubJob(), Module::SUCCESS);
    }
    DT_FUZZ_END()    
}

TEST_F(FuzzHetroRestore, ExecuteSubJob)
{
    AppProtect::RestoreJob restoreJob = RestoreJobSetup();
    std::shared_ptr<JobCommonInfo> jobInfo = make_shared<JobCommonInfo>(make_shared<RestoreJob>(restoreJob));
    m_hetroRestoreJobObj->m_jobCommonInfo = jobInfo;
    m_hetroRestoreJobObj->GetRestoreJobInfo();
    SubJob subJob;
    subJob.jobInfo = "{\"controlFileName\":\"test_control.txt\",\"SubTaskType\":1,\"Ext\":\"\"}";
    m_hetroRestoreJobObj->SetSubJob(std::make_shared<SubJob>(subJob));
    DT_FUZZ_START(0, 100000,(char*)"FuzzHetroRestore_ExecuteSubJob" ,0)
    {
        char *ext = DT_SetGetString(&g_Element[0], 4, 1000, (char *)"abc");
        std::string extendValue = ext;
        std::replace(extendValue.begin(), extendValue.end(), '\\', '/');
        subJob.jobInfo.append("{\"ControlFile\":\"\",")
              .append("\"SubTaskType\":1,").append("\"Ext\":\"").append(extendValue)
              .append("\"}");
        std::shared_ptr<SubJob> subJobptr = std::make_shared<SubJob>(subJob);
        m_hetroRestoreJobObj->SetSubJob(subJobptr);
        EXPECT_EQ(m_hetroRestoreJobObj->ExecuteSubJob(), MP_SUCCESS);
    }
    DT_FUZZ_END()    
}

TEST_F(FuzzHetroRestore, PostJob)
{
    AppProtect::RestoreJob restoreJob = RestoreJobSetup();
    std::shared_ptr<JobCommonInfo> jobInfo = make_shared<JobCommonInfo>(make_shared<RestoreJob>(restoreJob));
    m_hetroRestoreJobObj->m_jobCommonInfo = jobInfo;
    m_hetroRestoreJobObj->GetRestoreJobInfo();
    DT_FUZZ_START(0, 100000,(char*)"FuzzHetroRestore_PostJob" ,0)
    {
        char *remotePath = DT_SetGetString(&g_Element[0], 24, 1000 ,(char *)"/tmp/MetaFS/local/cache");
        m_hetroRestoreJobObj->m_restoreJobPtr->copies[0].repositories[0].remotePath = remotePath;
        EXPECT_EQ(m_hetroRestoreJobObj->PostJob(), Module::SUCCESS);
    }
    DT_FUZZ_END()
}