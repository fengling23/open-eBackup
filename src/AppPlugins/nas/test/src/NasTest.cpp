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
#include <list>
#include <iostream>
#include "gtest/gtest.h"
#include "gmock/gmock.h"
#include "log/Log.h"
#include "Module/src/common/Path.h"
#include "config_reader/ConfigIniReader.h"
#ifdef FUZZ_ENABLED
#include "secodeFuzz.h"
#endif

using ::testing::_;
using ::testing::AtLeast;
using testing::DoAll;
using testing::InitGoogleMock;
using ::testing::Return;
using ::testing::Sequence;
using ::testing::SetArgReferee;
using ::testing::Throw;
using namespace std;

namespace {
    const string PLUGIN_LOG_FILE = "NasPluginsLLT.log";
    constexpr auto MODULE = "NasTest";
}

class CNasTest : public testing::Test {
public:
    void SetUp();
    void TearDown();
    static void SetUpTestCase();
    static void TearDownTestCase();
};

void CNasTest::SetUp()
{}

void CNasTest::TearDown()
{}

void CNasTest::SetUpTestCase()
{}

void CNasTest::TearDownTestCase()
{}


TEST_F(CNasTest, Test1)
{
    EXPECT_EQ(true, true);
}

void ConfigPlugin(int argc, char** argv)
{
    Module::CPath::GetInstance().Init(argv[0]);
    cout << "Test log path: " << Module::CPath::GetInstance().GetLogPath() << endl;
    Module::CLogger::GetInstance().Init(
        PLUGIN_LOG_FILE.c_str(), Module::CPath::GetInstance().GetRootPath() + "/log");
    Module::CLogger::GetInstance().SetLogConf(0, 10, 100);
    return;
}

int main(int argc, char** argv)
{
    ConfigPlugin(argc, argv);
    ::testing::GTEST_FLAG(output) = "xml:./report/NasUT_report.xml";
    #ifdef FUZZ_ENABLED
    DT_Set_Report_Path((char *)"./log/"); //设置FUZZ报告输出路径
    DT_Enable_Leak_Check(0,0);
    #endif
    ::testing::InitGoogleMock(&argc, argv);
    HCP_Log(INFO, MODULE) << "======================= Start AppPlugin_NAS LLT ==========================" << HCPENDLOG;
    return RUN_ALL_TESTS();
}
