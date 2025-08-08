/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
#ifndef NAS_PLUGIN_H
#define NAS_PLUGIN_H
#include <string>
#include "ApplicationProtectBaseDataType_types.h"
#include "ApplicationProtectPlugin_types.h"
#include "ApplicationProtectFramework_types.h"
#include "job/CommonJobFactory.h"
#include "common/JsonHelper.h"

#define NASPLUGIN_API __attribute__ ((visibility("default")))
#ifdef __cplusplus
extern "C" {
#endif

struct HetroNasExtent {
    std::string m_protocol;
    std::string m_filters;

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_protocol, shareMode)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(m_filters, filters)
    END_SERIAL_MEMEBER
};

struct HetroDataLayOutExtend {
    std::string metaDataBackupType {};
    std::string backupFormat {};

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(metaDataBackupType, permissions_and_attributes)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(backupFormat, small_file_aggregation)
    END_SERIAL_MEMEBER
};


NASPLUGIN_API int AppInit(std::string &logPath);
NASPLUGIN_API void DiscoverHostCluster(ApplicationEnvironment& returnEnv, const ApplicationEnvironment& appEnv);
NASPLUGIN_API void DiscoverAppCluster(ApplicationEnvironment& returnEnv, const ApplicationEnvironment& appEnv,
    const Application& application);
NASPLUGIN_API JobFactoryBase* CreateFactory();

NASPLUGIN_API void CheckApplication(ActionResult& returnValue,
    const ApplicationEnvironment& appEnv, const Application& application);
NASPLUGIN_API void ListApplicationResource(std::vector<ApplicationResource>& returnValue,
    const ApplicationEnvironment& appEnv, const Application& application,
    const ApplicationResource& parentResource);
NASPLUGIN_API void ListApplicationResourceV2(ResourceResultByPage& returnValue, const ListResourceRequest& request);
NASPLUGIN_API void AbortJob(ActionResult& returnValue, const std::string& jobId,
    const std::string& subJobId, const std::string& appType);
NASPLUGIN_API void PauseJob(ActionResult& returnValue, const std::string& jobId,
    const std::string& subJobId, const std::string& appType);
NASPLUGIN_API void CheckBackupJobType(ActionResult& returnValue, const AppProtect::BackupJob& job);
NASPLUGIN_API void AllowBackupInLocalNode(ActionResult& returnValue, const AppProtect::BackupJob& job,
    const AppProtect::BackupLimit::type limit);
NASPLUGIN_API void AllowBackupSubJobInLocalNode(
    ActionResult& returnValue, const AppProtect::BackupJob& job, const AppProtect::SubJob& subJob);
NASPLUGIN_API void AllowRestoreInLocalNode(ActionResult& returnValue, const AppProtect::RestoreJob& job);
NASPLUGIN_API void AllowRestoreSubJobInLocalNode(
    ActionResult& returnValue, const AppProtect::RestoreJob& job, const AppProtect::SubJob& subJob);
NASPLUGIN_API void QueryJobPermission(AppProtect::JobPermission& returnJobPermission, const Application& application);
NASPLUGIN_API void DeliverTaskStatus(AppProtect::ActionResult& actionResult, const std::string& status,
    const std::string& jobId, const std::string& script);
bool ValidateFsPath(ActionResult& returnValue, std::string fsName);
#ifdef __cplusplus
}
#endif
#endif