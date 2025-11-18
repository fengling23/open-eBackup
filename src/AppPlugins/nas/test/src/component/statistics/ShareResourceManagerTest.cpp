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
#include "gtest/gtest.h"
#include "gmock/gmock.h"
#include "gmock/gmock-actions.h"
#include "statistics/ShareResourceManager.h"
#include "Module/src/common/JsonHelper.h"
#include <memory>
#include <time.h>

using ::testing::_;
using ::testing::Invoke;
using ::testing::AtLeast;
using testing::DoAll;
using testing::InitGoogleMock;
using ::testing::Return;
using ::testing::Sequence;
using ::testing::SetArgReferee;
using ::testing::Throw;
using ::testing::Mock;
using namespace std;

namespace {
    const uint64_t COMMANDJOBTYPE_TEST = 999;
    struct TestResourceInfo {
        int64_t lastLogReportTime {0};
        uint64_t dirNum {0}; 
        uint64_t fileNum {0}; 
        uint64_t dirFailedNum {0}; 
        uint64_t fileFailedNum {0}; 
        uint64_t dataSize {0}; 

        BEGIN_SERIAL_MEMEBER
        SERIAL_MEMBER_TO_SPECIFIED_NAME(lastLogReportTime, lastLogReportTime)
        SERIAL_MEMBER_TO_SPECIFIED_NAME(dirNum, dirNum)
        SERIAL_MEMBER_TO_SPECIFIED_NAME(fileNum, fileNum)
        SERIAL_MEMBER_TO_SPECIFIED_NAME(dirFailedNum, dirFailedNum)
        SERIAL_MEMBER_TO_SPECIFIED_NAME(fileFailedNum, fileFailedNum)
        SERIAL_MEMBER_TO_SPECIFIED_NAME(dataSize, dataSize)
        END_SERIAL_MEMEBER
    };
}

class ShareResourceManagerTest : public testing::Test {
public:
    void SetUp();
    void TearDown();
    static void SetUpTestCase();
    static void TearDownTestCase();
    Stub stub;
    // std::shared_ptr<ShareResourceManager> m_ins {};
};

static void returnVoidStub(void* obj)
{
    return;
}

void ShareResourceManagerTest::SetUp()
{
    stub.set(sleep, returnVoidStub);
}

void ShareResourceManagerTest::TearDown()
{
}

void ShareResourceManagerTest::SetUpTestCase()
{
    ShareResourceManager::GetInstance().SetResourcePath("/home/statistics/", "123");
}

void ShareResourceManagerTest::TearDownTestCase()
{
}

static time_t Stub_GetCurrentTimeInSeconds_time(void* obj)
{
    return 20;
}

/*
* 用例名称：初始化备份统计信息
* 前置条件：设置了统计信息存放目录
* check点：初始化备份统计信息成功
*/
TEST_F(ShareResourceManagerTest, Init_Backup_Static_SUCCESS)
{
    std::string jobId = "12345";
    TestResourceInfo resourceInfo;
    bool bResult = ShareResourceManager::GetInstance().InitResource(ShareResourceType::BACKUP, jobId, resourceInfo);
    EXPECT_EQ(bResult, true);
   
}

/*
* 用例名称：初始化扫描统计信息
* 前置条件：设置了统计信息存放目录
* check点：初始化扫描统计信息成功
*/
TEST_F(ShareResourceManagerTest, Init_Scan_Static_SUCCESS)
{
    std::string jobId = "12345";
    TestResourceInfo resourceInfo;
    bool bResult = ShareResourceManager::GetInstance().InitResource(ShareResourceType::SCAN, jobId, resourceInfo);
    EXPECT_EQ(bResult, true);
   
}

/*
* 用例名称：更新备份统计信息
* 前置条件：设置了统计信息存放目录
* check点：更新统计信息成功
*/
TEST_F(ShareResourceManagerTest, Update_Backup_Static_SUCCESS)
{
    std::string jobId = "12345";
    TestResourceInfo resourceInfo;
    resourceInfo.dirNum = 100;
    resourceInfo.fileNum = 300;
    resourceInfo.dirFailedNum = 5;
    bool bResult = ShareResourceManager::GetInstance().UpdateResource(ShareResourceType::BACKUP, jobId, resourceInfo);
    EXPECT_EQ(bResult, true);
}

/*
* 用例名称：查询备份统计信息
* 前置条件：设置了统计信息存放目录
* check点：更新统计信息成功
*/
TEST_F(ShareResourceManagerTest, Query_Backup_Static_SUCCESS)
{
    std::string jobId = "12345";
    TestResourceInfo resourceInfo;
    resourceInfo.dirNum = 1000;
    resourceInfo.fileNum = 3000;
    resourceInfo.dirFailedNum = 50;
    bool bResult = ShareResourceManager::GetInstance().UpdateResource(ShareResourceType::BACKUP, jobId, resourceInfo);
    TestResourceInfo queryResourceResult;
    bool queryResult = ShareResourceManager::GetInstance().QueryResource(ShareResourceType::BACKUP, jobId, queryResourceResult);
    bool result = bResult && queryResult && queryResourceResult.dirNum == resourceInfo.dirNum;
    EXPECT_EQ(result, true);
    TestResourceInfo queryResourceResult_2;
    std::string fileName = ShareResourceManager::GetInstance().GetFileName(ShareResourceType::BACKUP, jobId);
    queryResult = ShareResourceManager::GetInstance().QueryResource(fileName, queryResourceResult_2);
    result = queryResult && queryResourceResult_2.dirNum == resourceInfo.dirNum;
    EXPECT_TRUE(result);
}

/*
* 用例名称：添加备份统计信息
* 前置条件：设置了统计信息存放目录
* check点：添加备份统计信息成功
*/
TEST_F(ShareResourceManagerTest, Add_Backup_Static_SUCCESS)
{
    std::string jobId = "12345";
    TestResourceInfo resourceInfo;
    resourceInfo.dirNum = 2000;
    resourceInfo.fileNum = 5000;
    resourceInfo.dirFailedNum = 60;
    ShareResourceManager::GetInstance().Wait(ShareResourceType::BACKUP,jobId);
    bool bResult = ShareResourceManager::GetInstance().UpdateResource(ShareResourceType::BACKUP, jobId, resourceInfo);
    TestResourceInfo queryResourceResult;
    bool queryResult = ShareResourceManager::GetInstance().QueryResource(ShareResourceType::BACKUP, jobId, queryResourceResult);
    resourceInfo.dirNum += queryResourceResult.dirNum;
    resourceInfo.fileNum += queryResourceResult.fileNum;
    resourceInfo.dirFailedNum += queryResourceResult.dirFailedNum;
    bool updateAddRet = ShareResourceManager::GetInstance().UpdateResource(ShareResourceType::BACKUP, jobId, resourceInfo);
    bool queryAddResult = ShareResourceManager::GetInstance().QueryResource(ShareResourceType::BACKUP, jobId, queryResourceResult);
    ShareResourceManager::GetInstance().Signal(ShareResourceType::BACKUP,jobId);
    bool lastResult = updateAddRet && queryAddResult && queryResourceResult.dirNum == resourceInfo.dirNum;
    EXPECT_EQ(lastResult, true);
}

/*
* 用例名称：删除备份统计信息
* 前置条件：设置了统计信息存放目录
* check点：删除统计信息成功
*/
TEST_F(ShareResourceManagerTest, Delete_Static_SUCCESS)
{
    std::string jobId = "12345";
    bool bDelBackupResult = ShareResourceManager::GetInstance().DeleteResource(ShareResourceType::BACKUP, jobId);
    bool bDelScanResult = ShareResourceManager::GetInstance().DeleteResource(ShareResourceType::SCAN, jobId);
    EXPECT_EQ(bDelBackupResult&&bDelScanResult, true);
}

/*
* 用例名称：CanReportStatToPM
* 前置条件：设置了统计信息存放目录
* check点：扫描Report成功
*/
TEST_F(ShareResourceManagerTest, CanReportStatToPM)
{
    string mainTaskId = "aa";
    time_t timep = 0;
    ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("aa", timep));
    ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("bb", timep));
    ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("aa", timep));
    bool ret = ShareResourceManager::GetInstance().CanReportStatToPM(mainTaskId);
    EXPECT_EQ(ret, true);
}

/*
* 用例名称：CanReportStatToPM2
* 前置条件：设置了统计信息存放目录
* check点：扫描Report失败
*/
TEST_F(ShareResourceManagerTest, CanReportStatToPM2)
{
    string mainTaskId = "cc";
    time_t timep = 0;
    ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("aa", timep));
    ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("bb", timep));
    ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("aa", timep));
    bool ret = ShareResourceManager::GetInstance().CanReportStatToPM(mainTaskId);
    EXPECT_EQ(ret, false);
}

/*
* 用例名称：CanReportStatToPM3
* 前置条件：设置了统计信息存放目录
* check点：扫描Report失败
*/
// TEST_F(ShareResourceManagerTest, CanReportStatToPM3)
// {
//     string mainTaskId = "bb";
//     time_t timep = 0;
//     ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("aa", timep));
//     ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("bb", timep));
//     ShareResourceManager::GetInstance().m_TaskReportMap.insert(pair<string, time_t>("aa", timep));
//     stub.set(()ADDR(PluginUtils, GetCurrentTimeInSeconds), Stub_GetCurrentTimeInSeconds_time);
//     bool ret = ShareResourceManager::GetInstance().CanReportStatToPM(mainTaskId);
//     EXPECT_EQ(ret, false);
// }