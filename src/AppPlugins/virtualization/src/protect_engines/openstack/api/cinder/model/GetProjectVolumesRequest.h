/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file GetProjectVolumesRequest.h
 * @author x00515795
 * @brief 获取项目下所有的云硬盘
 * @version 0.1
 * @date 2022-12-15
 */
#ifndef GET_PROJECT_VOLUMES_REQUEST_H
#define GET_PROJECT_VOLUMES_REQUEST_H
 
#include <string>
#include "common/model/ModelBase.h"
#include "common/token_mgr/TokenDetail.h"
#include "protect_engines/openstack/common/OpenStackMacros.h"

using VirtPlugin::ModelBase;
using VirtPlugin::ApiType;
using VirtPlugin::Scope;
OPENSTACK_PLUGIN_NAMESPACE_BEGIN
 
class GetProjectVolumesRequest : public ModelBase {
public:
    GetProjectVolumesRequest();
    ~GetProjectVolumesRequest();
 
    virtual Scope GetScopeType() const override;
    ApiType GetApiType() override;

    int32_t GetVolumeOffSet() const;
    void SetVolumeOffset(int32_t offset);
    bool GetVolumeOffsetIsSet() const;

    int32_t GetVolumeLimit() const;
    void SetVolumeLimit(int32_t limit);
    bool GetVolumeLimitIsSet() const;
    void SetSnapShotId(const std::string &snapshotId);
    std::string GetSnapShotId() const;
    void SetVolumeStatus(const std::string &status);
    std::string GetVolumeStatus() const;
    
protected:
    int32_t m_offset;
    bool m_offstIsSet = false;
    int32_t m_limit;
    bool m_limitIsSet = false;
    std::string m_status = "";
    bool m_statusIsSet = false;
    std::string m_snapshotId = "";
    std::string m_volumeStatus = "";
};
 
OPENSTACK_PLUGIN_NAMESPACE_END
 
#endif