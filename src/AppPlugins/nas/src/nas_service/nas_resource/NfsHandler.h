/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * Description:
 * Author: m00615939
 * Create: 2022-05-07
 */

#ifndef APPPLUGIN_NAS_NFSHANDLER_H
#define APPPLUGIN_NAS_NFSHANDLER_H
#include "ApplicationManager.h"
class NfsHandler : public ApplicationManager {
public:
    NfsHandler() = default;
    virtual ~NfsHandler() noexcept {}
    void ListNativeResource(FileResourceInfo& resourceInfo,
    const ListResourceParam& listResourceParam) override;
    void ListAggregateResource(FileResourceInfo& resourceInfo,
    const ListResourceParam& listResourceParam) override;
};


#endif // APPPLUGIN_NAS_NFSHANDLER_H
