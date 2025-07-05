/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file HcsCinderClient.h
 * @author l00601328
 * @brief HcsCinderClient
 * @version 0.1
 * @date 2022-08-18
 */
#ifndef HCS_CINDER_CLIENT_H
#define HCS_CINDER_CLIENT_H

#include "log/Log.h"
#include "protect_engines/hcs/utils/HCSTokenMgr.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/hcs/common/HcsConstants.h"
#include "protect_engines/hcs/api/cinder/model/ShowSnapshotListRequest.h"
#include "protect_engines/hcs/api/cinder/model/ShowSnapshotListResponse.h"
#include "protect_engines/openstack/api/cinder/CinderClient.h"
#include "protect_engines/openstack/api/cinder/model/GetSnapshotRequest.h"
#include "protect_engines/openstack/api/cinder/model/GetSnapshotResponse.h"

using namespace VirtPlugin;
using OpenStackPlugin::CinderClient;
using OpenStackPlugin::GetSnapshotResponse;
using OpenStackPlugin::GetSnapshotRequest;

class SnapshotProviderAuth {
public:
    std::string m_lunID;    // 快照 lunID
    std::string m_sn;       // 快照 sn

    std::string m_snapName;    // 分布式快照名称

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_lunID, lun_id)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_sn, sn)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_snapName, snap_name)
    END_SERIAL_MEMEBER
};

namespace HcsPlugin {
class HcsCinderClient : public CinderClient {
public:
    HcsCinderClient() {};
    virtual ~HcsCinderClient() {};

    bool CheckParams(ModelBase& model) override;
    std::shared_ptr<GetSnapshotResponse> GetSnapshot(GetSnapshotRequest &request) override;
    std::shared_ptr<ShowSnapshotListResponse> ShowSnapshotList(ShowSnapshotListRequest &request);

protected:
    bool GetTokenEndPoint(ModelBase &request, std::string &tokenStr, std::string &endpoint) override;
    void FormRequestInfo(ModelBase &srcRequest, ModelBase &dstRequest) override;
};
}
#endif