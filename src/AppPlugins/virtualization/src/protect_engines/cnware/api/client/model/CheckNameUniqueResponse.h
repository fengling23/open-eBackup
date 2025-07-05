/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file CheckNameUniqueResponse.h
 * @author
 * @brief CNware检查虚拟机名称是否唯一,请求消息类
 * @version 0.1
 * @date 2024-01.27
 */

#ifndef CHECH_NAME_UNIQUE_RESPONSE_H
#define CHECH_NAME_UNIQUE_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
struct ResOfNameCheck {
    bool mName;
    bool mDomainName;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mName, name)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(mDomainName, domainname)
    END_SERIAL_MEMEBER
};

class CheckNameUniqueResponse : public VirtPlugin::ResponseModel {
public:
    CheckNameUniqueResponse() {};
    ~CheckNameUniqueResponse() {};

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

    ResOfNameCheck GetDevices()
    {
        return m_checkRes;
    }

private:
    ResOfNameCheck m_checkRes;
};
};

#endif