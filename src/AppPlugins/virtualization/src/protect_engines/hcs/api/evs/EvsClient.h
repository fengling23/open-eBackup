/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file EvsClient.h
 * @author jwx941406
 * @brief HCS evs client
 * @version 0.1
 * @date 2022-07-26
 */
#ifndef HCS_EVS_CLIENT_H
#define HCS_EVS_CLIENT_H

#include "log/Log.h"
#include "common/client/RestClient.h"
#include "protect_engines/hcs/utils/HCSTokenMgr.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/hcs/api/evs/model/ShowVolumeRequest.h"
#include "protect_engines/hcs/api/evs/model/ShowVolumeResponse.h"
#include "protect_engines/hcs/api/evs/model/VolumeDetail.h"
#include "protect_engines/hcs/api/ecs/model/GetServerDetailsRequest.h"
#include "protect_engines/hcs/api/ecs/model/GetServerDetailsResponse.h"
#include "protect_engines/hcs/api/ecs/model/GetServerListRequest.h"
#include "protect_engines/hcs/api/ecs/model/GetServerListResponse.h"
#include "protect_engines/openstack/api/cinder/model/DeleteSnapshotResponse.h"
#include "protect_engines/openstack/api/cinder/model/DeleteSnapshotRequest.h"

namespace HcsPlugin {
class EvsClient : RestClient {
public:
    EvsClient() {};
    virtual ~EvsClient() {};

    bool CheckParams(ModelBase& model) override;

    std::shared_ptr<ShowVolumeResponse> ShowVolumeDetail(ShowVolumeRequest &request);
    std::shared_ptr<ShowVolumeDetailResponse> ShowVolumeDetailList(ShowVolumeListRequest &request);
    std::shared_ptr<OpenStackPlugin::DeleteSnapshotResponse> DeleteSnapshot(
        OpenStackPlugin::DeleteSnapshotRequest &request);

protected:
    bool UpdateToken(ModelBase &request, std::string &tokenStr) override;

private:
    bool GetServerDetailsCheckParams(ModelBase &model);
};
}
#endif