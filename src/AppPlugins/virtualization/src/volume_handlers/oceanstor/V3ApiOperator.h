/* *
 * Copyright (c) Huawei Technologies Co., Ltd. 2019-2019. All rights reserved.
 *
 * @file V3ApiOperator.h
 * @brief
 * @version 0.1
 * @date 2020-06-03
 *
 */
#ifndef V3_API_OPERATOR_H
#define V3_API_OPERATOR_H

#include <boost/filesystem.hpp>
#include <boost/filesystem/fstream.hpp>
#include <boost/property_tree/ini_parser.hpp>
#include <boost/property_tree/ptree.hpp>
#include <utility>
#include "define/Types.h"
#include "log/Log.h"
#include "curl_http/HttpClientInterface.h"
#include "common/CleanMemPwd.h"
#include "volume_handlers/common/ControlDevice.h"
#include "volume_handlers/common/DiskCommDef.h"
#include "json/json.h"
#include "common/Constants.h"
#include "SessionCache.h"
#include "ApiOperator.h"

namespace VirtPlugin {
class V3ApiOperator : public ApiOperator {
public:
    explicit V3ApiOperator(ControlDeviceInfo deviceInfo) : ApiOperator(deviceInfo)
    {}
    ~V3ApiOperator() override
    {}
    int32_t CreateMappingSet(const std::string& objId, MO_TYPE objType) override;
    int32_t DeleteMappingSet(const std::string& objId, MO_TYPE objType) override;
private:
    DeviceMessage m_deviceMessage {};
    bool m_deleteHost = false;
    std::mutex m_infoFileMutext;
};
}

#endif  // V3_API_OPERATOR_H