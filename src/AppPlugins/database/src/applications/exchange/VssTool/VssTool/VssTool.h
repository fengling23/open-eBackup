/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023. All rights reserved.
 */
#pragma once
#include "TargetEnv.h"
#include "VssBackup.h"
#include "VssRestore.h"
#include "VssLog.h"

const int LEAST_VSSTOOL_INPUT_COUNT = 2;
const int BACKUP_INPUT_COUNT = 8;
const int DELETE_SNAPSHOT_INPUT_COUNT = 3;

const int VSSTOOL_SUCCESS = 0;
const int VSSTOOL_FAILED = -1;