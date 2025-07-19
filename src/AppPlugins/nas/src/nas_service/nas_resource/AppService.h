/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * Author: madingding 00615939
 * Create: 2022/06/01
 */

#ifndef APPPLUGIN_NAS_APPSERVICE_H
#define APPPLUGIN_NAS_APPSERVICE_H
#include "ApplicationService.h"
#include "PluginUtilities.h"
#include "ApplicationServiceDataType.h"

namespace AppServiceExport {
    /**
     * query application list by one apptype in the host, no authentication, synchronization function
     * .eg query the oracle database list in the host
     * appType: query application type
     *
     * @param appType
    */
    void DiscoverApplications(std::vector<Application>& returnValue, const std::string& appType);

    /**
     * check application exist with authentication, synchronization function
     * application: check application information
     * auth: application authentication
     *
     * @param application
     * @param auth
    */
    void CheckApplication(
        ActionResult& returnValue, const ApplicationEnvironment& appEnv, const Application& application);

    /**
     * list appliation resource, synchronization function
     * application: check application information
     * parentResource: query child resource of the parentResource
     * auth: application authentication
     *
     * @param application
     * @param parentResource
     * @param auth
    */
    void ListApplicationResource(
        std::vector<ApplicationResource>& returnValue, const ApplicationEnvironment& appEnv,
        const Application& application, const ApplicationResource& parentResource);
    
     /**
     * Function description
     *     list appliation resource by page, synchronization function, .eg query data file of database
     * Parameters
     *     appEnv : protect application environment
     *     application : check application information
     *     parentResource : query child resource of the parentResource
     *     condition : query conditions
     * Return value
     *     application resource list in the host with one page, list is empty when no application resource exists
     * @param request
    */
    void ListApplicationResourceV2(AppProtect::ResourceResultByPage& returnValue,
        const AppProtect::ListResourceRequest& request);

    int CheckSmbConnection(const PluginUtils::CifsConnectParams& params);
    void TransformParm(ListResourceParam &returnResourceParam,
        const ListApplicationShareInfo& shareInfo,
        const Application& application,
        const ApplicationEnvironment& appEnv);
    void PrintListResourceParam(const ListResourceParam&  listResourceParam);
    bool getAuthTypeAndInitTGT(const Application& application, std::string &cifsAuthType);
    bool ConstructResourceParam(const AppProtect::ListResourceRequest& request, ListResourceParam& listResourceParam);
}

#endif // APPPLUGIN_NAS_APPSERVICE_H