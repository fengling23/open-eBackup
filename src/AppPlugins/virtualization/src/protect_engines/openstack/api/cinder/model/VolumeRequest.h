/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file CreateVolumeRequest.h
 * @author h00668904
 * @brief 卷的增(add)删(delete)改(update)查(query)
 * @version 0.1
 * @date 2022-12-19
 */
#ifndef OPENSTACK_VOLUME_REQUEST_H
#define OPENSTACK_VOLUME_REQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"
#include "common/token_mgr/TokenDetail.h"
#include "VolumeDetail.h"

using VirtPlugin::ApiType;
using VirtPlugin::Scope;

OPENSTACK_PLUGIN_NAMESPACE_BEGIN

class VolumeRequest : public VirtPlugin::ModelBase {
public:
    VolumeRequest();
    ~VolumeRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;
    // add use
    void SetNewVolumeInfo(const VolumeRequestBody& confInfo);
    bool BuildCreateBody(std::string& reqBody);
    // delete, no need function call
    // update, no needs
    // query use
    std::string GetVolumeId() const;
    void SetVolumeId(const std::string& volumeId);
    void SetBody(std::string body);
    std::string GetBody();

protected:
    std::string m_projectId;
    VolumeRequestBody m_newVolumeConfInfo;
    std::string m_volumeId;
    std::string m_body;
};

OPENSTACK_PLUGIN_NAMESPACE_END

#endif