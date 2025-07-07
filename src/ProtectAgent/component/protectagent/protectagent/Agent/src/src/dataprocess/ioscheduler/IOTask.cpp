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
#include "dataprocess/ioscheduler/IOTask.h"
#include "common/Log.h"
#include "dataprocess/datapath/VMwareNativeDataPathImpl.h"

const char ZERO_ARR[VMWARE_DATABLOCK_SIZE] = {0};
void IOTask::Exec()
{
    if (m_reader.get() == nullptr || m_writer.get() == nullptr || m_buffer.get() == nullptr) {
        COMMLOG(OS_LOG_ERROR, "Reader or writer is not set for this io task");
        return;
    }
    mp_int32 rv;
    if (m_isStorageLun) {
        if (!ExecStorageBP()) {
            COMMLOG(OS_LOG_ERROR, "ExecStorage backup failed");
            return;
        }
    } else {
        // 读端获取到数据后交由写端写
        rv = m_reader->Read(m_startAddr, m_bufferSize, m_buffer.get());
        if (rv != VIX_OK) {
            COMMLOG(OS_LOG_ERROR, "Read IO <'%llu', '%llu'> failed, ret: '%d'", m_startAddr, m_bufferSize, rv);
            m_errDesc = m_reader->GetErrDesc();
            m_result = -1;
            return;
        }
    }

    if (m_taskType == VMWARE_VM_BACKUP) {
        if (m_bufferSize <= VMWARE_DATABLOCK_SIZE) {
            if (memcmp(m_buffer.get(), ZERO_ARR, m_bufferSize) == 0) {
                m_zero = true;
                return;
            }
        }
    }

    rv = m_writer->Write(m_startAddr, m_bufferSize, m_buffer.get());
    if (rv != VIX_OK) {
        COMMLOG(OS_LOG_ERROR, "Write IO <'%llu', '%llu'> failed, ret: '%d'", m_startAddr, m_bufferSize, rv);
        m_errDesc = m_writer->GetErrDesc();
        m_result = -1;
        return;
    }
}

bool IOTask::ExecStorageBP()
{
    mp_int32 rv;
    if (m_snapType == VMWARE_VM_INCR_BACKUP) {
        rv = m_writer->Read(m_startAddr, m_bufferSize, m_buffer.get());
        if (rv != VIX_OK) {
            COMMLOG(OS_LOG_ERROR, "Storage backup incr Read IO <'%llu', '%llu'> failed, ret: '%d'", m_startAddr,
                    m_bufferSize, rv);
            m_errDesc = m_writer->GetErrDesc();
            m_result = -1;
            return false;
        }
    } else {
        memset_s(m_buffer.get(), VMWARE_DATABLOCK_SIZE, 0, VMWARE_DATABLOCK_SIZE);
    }
    for (const auto &range : m_physicDirtyRanges) {
        // 存储层lun
        uint64_t length = range.length;
        rv = m_reader->Read(range.physicStart, length, m_buffer.get() + range.logicStart);
        if (rv != VIX_OK) {
            COMMLOG(OS_LOG_ERROR, "Read IO <'%llu', '%llu'> failed, ret: '%d'", range.physicStart, length, rv);
            m_errDesc = m_reader->GetErrDesc();
            m_result = -1;
            return false;
        }
    }
    return true;
}