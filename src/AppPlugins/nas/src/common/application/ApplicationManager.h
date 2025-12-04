/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * Description:
 * Author: m00615939
 * Create: 2022-05-06
 */

#ifndef APPPLUGIN_NAS_APPLICATIONMANAGER_H
#define APPPLUGIN_NAS_APPLICATIONMANAGER_H
#include <iostream>
#include <vector>
#include <memory>
#include "ApplicationServiceDataType.h"
#include "thrift_interface/ApplicationProtectBaseDataType_types.h"
#include "thrift_interface/ApplicationProtectPlugin_types.h"
#include "thrift_interface/ApplicationProtectFramework_types.h"
class ApplicationManager {
public:
    ApplicationManager() = default;
    virtual ~ApplicationManager() = default;
    // 浏览资源入口
    void ListApplicationResource(
            AppProtect::ResourceResultByPage& returnValue,
            const ListResourceParam& listResourceParam);
protected:
    virtual void ListNativeResource(FileResourceInfo& resourceInfo,
                                    const ListResourceParam& listResourceParam) = 0;
    virtual void ListAggregateResource(FileResourceInfo& resourceInfo,
                                       const ListResourceParam& listResourceParam) = 0;
    inline void ThrowAppException(int errCode, const std::string& message) const
    {
        AppProtect::AppProtectPluginException appException;
        appException.__set_code(errCode);
        appException.__set_message(message);
        throw appException;
    }
private:
    void TransformResult(AppProtect::ResourceResultByPage& returnValue,
                         const FileResourceInfo& resourceInfo);
};
using AppManagerPtr = std::unique_ptr<ApplicationManager>;

#endif // APPPLUGIN_NAS_APPLICATIONMANAGER_H

