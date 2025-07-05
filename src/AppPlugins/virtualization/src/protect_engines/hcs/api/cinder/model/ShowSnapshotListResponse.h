/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ShowSnapshotListResponse.h
 * @author l00601328
 * @brief ShowSnapshotListResponse
 * @version 0.1
 * @date 2022-07-25
 */
#ifndef HCS_SHOW_SNAPSHOT_LIST_RESPONSE_H
#define HCS_SHOW_SNAPSHOT_LIST_RESPONSE_H

#include <common/JsonHelper.h>
#include "common/model/ResponseModel.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/openstack/api/cinder/model/SnapshotDetails.h"

using namespace VirtPlugin;
using OpenStackPlugin::SnapshotDetialList;

namespace HcsPlugin {
class ShowSnapshotListResponse : public ResponseModel {
public:
    ShowSnapshotListResponse();
    ~ShowSnapshotListResponse();

    bool Serial();
    SnapshotDetialList GetSnapshotList() const;

protected:
    SnapshotDetialList m_snapshotList;
};
}

#endif
