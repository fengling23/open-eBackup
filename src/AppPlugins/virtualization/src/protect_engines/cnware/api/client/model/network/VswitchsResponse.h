/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file VswitchsResponse.h
 * @author
 * @brief CNware创建空的磁盘,返回消息类
 * @version 0.1
 * @date 2024-03.01
 */
#ifndef VSWITCHS_RESPONSE_H
#define VSWITCHS_RESPONSE_H

#include <string>
#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"

namespace CNwarePlugin {
 
class VswitchsResponse : public VirtPlugin::ResponseModel {
public:
    VswitchsResponse() {}
    ~VswitchsResponse() {}
 
    bool Serial()
    {
        if (m_body.empty()) {
            return false;
        }
        Json::Value js;
        if (!Module::JsonHelper::JsonStringToJsonValue(m_body, js)) {
            ERRLOG("Convert VswitchsResponse failed.");
            return false;
        }
        for (auto &vs : js) {
            VswitchsRes res;
            if (!Module::JsonHelper::JsonValueToStruct(vs, res)) {
                ERRLOG("Convert VswitchsResponse struct failed.");
                return false;
            }
            m_taskRes.emplace_back(res);
        }
        return true;
    }
 
    std::vector<VswitchsRes> GetVswitchsRes()
    {
        return m_taskRes;
    }
private:
    std::vector<VswitchsRes> m_taskRes;
};
};

#endif