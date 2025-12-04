/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * @file NfsHandler.cpp
 * @version 0.1
 * @date 2022-05-24
 * @author m00615939
 * @brief
 */

#include "NfsHandler.h"
#include "ProtectPluginFactory.h"

static AutoRegAppManager<NfsHandler> g_autoReg{ResourceType::NFS};

void NfsHandler::ListNativeResource(FileResourceInfo& resourceInfo,
                                    const ListResourceParam& listResourceParam)
{
    return;
}

void NfsHandler::ListAggregateResource(FileResourceInfo& resourceInfo,
                                       const ListResourceParam& listResourceParam)
{
    return;
}
