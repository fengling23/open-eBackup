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
#include "DemoVolumeHandler.h"

namespace DemoPlugin {

int32_t DemoVolumeHandler::Open(const VolOpenMode &mode)
{
    INFOLOG("Open demo volume");
    return SUCCESS;
}

/**
 * @brief 写卷
 *
 * @param offsetInBytes -- where to write in target file
 * @param bufSizeInBytes -- how long to write in target file
 * @param buf -- where the data is
 * @return int32_t
 */

int32_t DemoVolumeHandler::WriteBlocks(const uint64_t &offsetInBytes, uint64_t &bufSizeInBytes,
                                         std::shared_ptr<uint8_t[]> &buf)
{
    INFOLOG("write demo blocks");
    return SUCCESS;
}

/**
 * @brief 打开卷
 *
 * @param mode
 * @param jobInfo 任务信息，包括前一次快照和当前快照信息
 * @return int32_t
 */
int32_t DemoVolumeHandler::Open(const VolOpenMode &mode, const BackupSubJobInfo &jobInfo)
{
    INFOLOG("open demo volume");
    return SUCCESS;
}


int32_t DemoVolumeHandler::Close()
{
    INFOLOG("close demo volume");
    return SUCCESS;
}

int32_t DemoVolumeHandler::ReadBlocks(const uint64_t& offsetInBytes, uint64_t& bufferSizeInBytes,
    std::shared_ptr<uint8_t[]> &buffer, std::shared_ptr<uint8_t[]> &calBuffer, std::shared_ptr<uint8_t[]> &readBuffer)
{
    INFOLOG("Readblocks demo");
    return SUCCESS;
}

int32_t DemoVolumeHandler::GetDirtyRanges(const VolSnapInfo &preVolSnapshot, const VolSnapInfo &curVolSnapshot,
    DirtyRanges &dirtyRanges, const uint64_t startOffset, uint64_t &endOffset)
{
    INFOLOG("get dirty ranges demo");
    INFOLOG("startoffset: %ld, endOffset: %ld", startOffset, endOffset);
    DirtyRange everything(startOffset, 0);
    (void) dirtyRanges.AddRange(everything);
    return SUCCESS;
}

uint64_t DemoVolumeHandler::GetVolumeSize()
{
    INFOLOG("GetVolumeSize demo");
    return 0;
}

int32_t DemoVolumeHandler::TestDeviceConnection(const std::string &authExtendInfo, int32_t &erroCode)
{
    INFOLOG("Test device connection demo");
    return SUCCESS;
}

int32_t DemoVolumeHandler::CleanLeftovers()
{
    INFOLOG("clean leftovers demo");
    return SUCCESS;
}

int32_t DemoVolumeHandler::Flush()
{
    INFOLOG("flush demo");
    return SUCCESS;
}
}