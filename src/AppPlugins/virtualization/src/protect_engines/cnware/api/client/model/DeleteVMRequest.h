/**
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 *
 * @file DeleteVMRequest.h
 * @author h00606494
 * @brief
 * @version 0.1
 * @date 2024-01-30
 */

#ifndef __DELETE_VM_REQUEST_H__
#define __DELETE_VM_REQUEST_H__

#include "CNwareRequest.h"

namespace CNwarePlugin {

enum class DeleteVMType {
    DELETE_VM_KEEP_VOLUMES = 1,
    DELETE_VM_AND_VOLUMES,
    CLEAR_VM_DB_RECORD,
    DELETE_VM_AND_VOLUMES_ERASE
};

class DeleteVMRequest : public CNwareRequest {
public:
    DeleteVMRequest() = default;
    ~DeleteVMRequest() = default;

    void SetDeleteType(const DeleteVMType type)
    {
        m_deleteType = type;
    }

    DeleteVMType GetDeleteType()
    {
        return m_deleteType;
    }

    void SetIsNowDo(const bool deleteNow)
    {
        m_isNowDo = deleteNow;
    }

    bool GetIsNowDo()
    {
        return m_isNowDo;
    }

private:
    DeleteVMType m_deleteType = DeleteVMType::DELETE_VM_AND_VOLUMES;
    bool m_isNowDo = true;
};

};

#endif // __DELETE_VM_REQUEST_H__