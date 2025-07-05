/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file NutanixResponse.h
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-01-30
 */

#ifndef __NUTANIX_RESPONSE_H__
#define __NUTANIX_RESPONSE_H__

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "NutanixAPICommon.h"
namespace NutanixPlugin {
    template<typename resultT>
    class NutanixResponse : public VirtPlugin::ResponseModel {
    public:
        NutanixResponse() {}
        ~NutanixResponse() {}

        bool Serial()
        {
            if (m_body.empty()) {
                ERRLOG("body is empty.");
                return false;
            }
            if (!Module::JsonHelper::JsonStringToStruct(m_body, m_result)) {
                ERRLOG("Convert %s failed.", WIPE_SENSITIVE(m_body).c_str());
                return false;
            }
            return true;
        }
        const resultT &GetResult()
        {
            return m_result;
        }
    private:
        resultT m_result;
    };
};
#endif