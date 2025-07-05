/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 *
 * @file ShowVolumeResponse.h
 * @author jwx941406
 * @brief 磁盘信息响应体
 * @version 0.1
 * @date 2022-06-7-8
 */
#ifndef __SHOW_VOLUME_RESPONSE_H__
#define __SHOW_VOLUME_RESPONSE_H__

#include "common/model/ResponseModel.h"
#include "protect_engines/hcs/common/HcsMacros.h"
#include "protect_engines/hcs/api/evs/model/VolumeDetail.h"

using namespace VirtPlugin;

namespace HcsPlugin {
class ShowVolumeResponse : public ResponseModel {
public:
    ShowVolumeResponse();
    virtual ~ShowVolumeResponse();

    bool Serial();
    HSCVolDetail GetHSCVolDetail() const;
    std::string GetArch() const;
    std::string GetStatus() const;
    uint64_t GetSize() const;
    std::vector<Attachments> GetAttachPoints() const;
    std::string GetDSType() const;
    std::string GetDSSN() const;
    std::string GetLUNID() const;
    std::string GetLUNWWN() const;
    std::string GetName() const;
    std::string GetVolId() const;
    std::string GetVolBootable() const;
    std::string GetStorageIp() const;
    int32_t GetPoolId() const;
    std::string GetVolNameOnStorage() const;

protected:
    HSCVolDetail m_volumeDetail;
};

class ShowVolumeDetailResponse : public ResponseModel {
public:
    ShowVolumeDetailResponse() {}
    virtual ~ShowVolumeDetailResponse() {}

    bool Serial();
    VolumeDetailList GetHSCVolDetail() const;
protected:
    VolumeDetailList m_volumeDetailList;
};
}

#endif