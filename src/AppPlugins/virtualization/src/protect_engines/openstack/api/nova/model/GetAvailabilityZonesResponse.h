/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 *
 * @file GetAvailabilityZonesResponse.h
 * @author l30048621
 * @brief 获取az
 * @version 0.1
 * @date 2023-12-4
 */
#ifndef GET_AVAILABILITY_ZONES_RESPONSE_H
#define GET_AVAILABILITY_ZONES_RESPONSE_H
 
#include <string>
#include "common/model/ResponseModel.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "protect_engines/openstack/common/Structs.h"

OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetAvailabilityZonesResponse : public VirtPlugin::ResponseModel {
public:
    GetAvailabilityZonesResponse() {}
    ~GetAvailabilityZonesResponse() {}
 
    bool Serial() {
        if (m_body.empty()) {
            ERRLOG("Null response body.");
            return false;
        }
        if (!Module::JsonHelper::JsonStringToStruct(m_body, m_availabilityZones)) {
            ERRLOG("Failed to trans data from json string to struct.");
            return false;
        }
        return true;
    }

    AvailabilityZoneInfoList GetAvailabilityZones() const
    {
        return m_availabilityZones;
    }

protected:
    AvailabilityZoneInfoList m_availabilityZones;
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif