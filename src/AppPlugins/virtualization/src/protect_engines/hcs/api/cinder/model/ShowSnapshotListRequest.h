/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ShowSnapshotListRequest.h
 * @author h00606494
 * @brief ShowSnapshotListRequest
 * @version 0.1
 * @date 2022-7-11
 */
#ifndef SHOW_SNAPSHOT_LIST_REQUEST_H
#define SHOW_SNAPSHOT_LIST_REQUEST_H

#include <string>
#include "common/model/ModelBase.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "common/token_mgr/TokenDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class ShowSnapshotListRequest : public ModelBase {
public:
    ShowSnapshotListRequest();
    virtual ~ShowSnapshotListRequest();

    virtual Scope GetScopeType() const override;
    virtual ApiType GetApiType() override;

    int32_t GetLimit() const;
    bool LimitIsSet() const;
    void UnsetLimit();
    void SetLimit(const int32_t& limit);

    int32_t GetOffset() const;
    bool OffsetIsSet() const;
    void UnsetOffset();
    void SetOffset(const int32_t& offset);

    std::string GetVolumeId() const;
    bool VolumeIdIsSet() const;
    void SetVolumeId(const std::string& id);

protected:
    int32_t m_limit;
    bool m_limitIsSet { false };

    int32_t m_offset;
    bool m_offsetIsSet { false };

    std::string m_volumeID;
    bool m_volumeIDIsSet { false };
};
}

#endif // SHOW_SNAPSHOT_LIST_REQUEST_H
