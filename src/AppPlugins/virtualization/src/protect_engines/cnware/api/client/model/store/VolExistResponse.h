/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file VolExistResponse.h
 * @author y30044448
 * @brief 存储池查询返回类
 * @version 0.1
 * @date 2023-11-23
 */

#ifndef __VOLEXIST_RESPONSE_H__
#define __VOLEXIST_RESPONSE_H__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
class VolExistResponse : public VirtPlugin::ResponseModel {
public:
    VolExistResponse() {}
    ~VolExistResponse() {}
    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        DBGLOG("Serial m_body: %s", WIPE_SENSITIVE(m_body).c_str());
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_data)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        return true;
    }

    bool IsExist()
    {
        return m_data.m_data.m_exist;
    }

private:
    VolExistInfo m_data;
};
}
#endif