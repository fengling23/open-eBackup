/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2023. All rights reserved.
 *
 * @file PortGroupResponse.h
 * @author y30044448
 * @brief 端口组查询返回类
 * @version 0.1
 * @date 2023-11-23
 */

#ifndef __PORTGROUP_RESPONSE_H__
#define __PORTGROUP_RESPONSE_H__

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {

class PortGroupResponse : public VirtPlugin::ResponseModel {
public:
    PortGroupResponse() {}
    ~PortGroupResponse() {}

    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        Json::Value js;
        if (!Module::JsonHelper::JsonStringToJsonValue(m_body, js)) {
            ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
            return false;
        }
        for (auto &unit : js) {
            PortGroup pg;
            if (!Module::JsonHelper::JsonValueToStruct(unit, pg)) {
                ERRLOG("Convert %s failed.", WIPE_SENSITIVE(unit).c_str());
                return false;
            }
            m_data.emplace_back(pg);
        }
        return true;
    }

    std::vector<PortGroup> GetPortGroupInfo()
    {
        return m_data;
    }

private:
    std::vector<PortGroup> m_data;
};
}
#endif