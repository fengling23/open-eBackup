/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CommonJobFactoryTest.cpp
 * @brief Common Job Factory Test
 * @version 1.6.0
 * @date 2023-12-11
 * @author z0080263
 */

#include "gtest/gtest.h"
#include "gmock/gmock.h"
#include "mockcpp/mockcpp.hpp"
#include "gmock/gmock-actions.h"
#include "CommonJobFactory.h"

using namespace Module;
using namespace AppProtect;
using namespace std;
using namespace AppServiceExport;

class CommonJobFactoryTest : public testing::Test {
public:
    void SetUp() {};
    void TearDown() {};
};

/*
 * 用例名称：获取备份实例成功
 * 前置条件：无
 * check点：实例指针是否为非空
 **/
TEST_F(CommonJobFactoryTest, CreateBackupJobSuccess)
{
    auto jobFactory = CommonJobFactory::GetInstance();
    ASSERT_NE(jobFactory, nullptr);
    auto data = std::make_shared<AppProtect::BackupJob>();
    ASSERT_NE(data, nullptr);
    data->jobParam.backupType == AppProtect::BackupJobType::FULL_BACKUP;
    auto jobInfo = std::make_shared<JobCommonInfo>(data);
    auto jobPtr = jobFactory->CreateJob(jobInfo, JobType::BACKUP);
    EXPECT_NE(jobFactory, nullptr);
}
