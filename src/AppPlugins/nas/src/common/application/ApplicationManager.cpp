/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * @file ApplicationManager.cpp
 * @version 0.1
 * @date 2022-05-24
 * @author m00615939
 * @brief
 */

#include "ApplicationManager.h"
#include "PluginConstants.h"
using namespace AppProtect;
void ApplicationManager::ListApplicationResource(ResourceResultByPage& returnValue,
                                                 const ListResourceParam& listResourceParam)
{
    std::string fileType = listResourceParam.resourceExtendInfo.fileType;
    FileResourceInfo resourceInfo;
    if (fileType == NATIVE_FILE_TYPE) {
        ListNativeResource(resourceInfo, listResourceParam);
    } else {
        ListAggregateResource(resourceInfo, listResourceParam);
    }
    returnValue.pageNo = listResourceParam.pageNo;
    returnValue.pageSize = listResourceParam.pageSize;
    TransformResult(returnValue, resourceInfo);
}

void ApplicationManager::TransformResult(ResourceResultByPage& returnValue,
                                         const FileResourceInfo& resourceInfo)
{
    returnValue.total = resourceInfo.totalCount;
    for (auto resourceInfo : resourceInfo.resourceDetailVec) {
        ApplicationResource resource;
        resource.__set_id(std::to_string(returnValue.total)); // ?????
        std::string extendInfo;
        if (!Module::JsonHelper::StructToJsonString(resourceInfo, extendInfo)) {
            continue;
        }
        resource.__set_extendInfo(extendInfo);
        returnValue.items.push_back(resource);
    }
}