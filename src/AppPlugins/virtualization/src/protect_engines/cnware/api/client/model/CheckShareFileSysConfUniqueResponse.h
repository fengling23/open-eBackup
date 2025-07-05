/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file CheckShareFileSysConfUniqueResponse.h
 * @author
 * @brief CNware检查共享文件系统配置唯一性,返回消息类
 * @version 0.1
 * @date 2024-01.30
 */
#ifndef CHECK_SHARE_FILE_SYS_CNOF_UNIQUE_RESPONSE_H
#define CHECK_SHARE_FILE_SYS_CNOF_UNIQUE_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

struct CheckStorageUniqueRsp {
    bool mDirectory = false;   // 目录是否存在

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mDirectory, directory)
    END_SERIAL_MEMEBER
};
class CheckShareFileSysConfUniqueResponse : public VirtPlugin::ResponseModel {
public:
    CheckShareFileSysConfUniqueResponse() {}
    ~CheckShareFileSysConfUniqueResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_checkRes)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }
    bool IsDirectoryExist()
    {
        return m_checkRes.mDirectory;
    }
private:
    CheckStorageUniqueRsp m_checkRes;
};
#endif