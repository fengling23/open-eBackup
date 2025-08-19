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
#include <set>
#include <map>
#include <unordered_map>
#include <cstdio>
#include <cstring>
#include <vector>
#include <algorithm>
#include <common/JsonHelper.h>
#include "common/Utils.h"
#include "demo_engine.h"
#include "protect_engines/cnware/CNwareProtectEngine.h"
#include "volume_handlers/demo_volume/DemoVolumeHandler.h"

using namespace VirtPlugin;

namespace DemoPlugin {

void DemoEngine::ListApplicationResourceV2(ResourceResultByPage& page, const ListResourceRequest& request)
{
    INFOLOG("Enter ListApplicationResourceV2");
    std::vector<ApplicationResource> resourceResults;
    ApplicationResource result;
    result.__set_type("VirtualDemo");
    result.__set_subType("VirtualDemoVm");
    result.__set_name("demo");
    result.__set_id(Uuid::GenerateUuid());
    result.__set_parentId(request.appEnv.id);
    resourceResults.emplace_back(result);
    page.__set_items(resourceResults);
    return;
}

int32_t DemoEngine::PreHook(const ExecHookParam &para)
{
    INFOLOG("Enter demo prehook");
    return SUCCESS;
}

int32_t DemoEngine::PostHook(const ExecHookParam &para)
{
    INFOLOG("Enter demo posthook");
    return SUCCESS;
}

// snapshot
int32_t DemoEngine::CreateSnapshot(SnapshotInfo &snapshot, std::string &errCode)
{
    INFOLOG("Enter demo createsnapshot");
    VolSnapInfo vol;
    vol.m_volUuid = "12345";
    vol.m_snapshotId = "12345";
    snapshot.m_volSnapList.push_back(vol);
    return SUCCESS;
}

int32_t DemoEngine::DeleteSnapshot(const SnapshotInfo &snapshot)
{
    INFOLOG("Enter demo deletesnapshot");
    return SUCCESS;
}

int32_t DemoEngine::QuerySnapshotExists(SnapshotInfo &snapshot)
{
    INFOLOG("Enter demo querysnapshotexists");
    snapshot.m_deleted = true;
    return SUCCESS;
}

int32_t DemoEngine::GetSnapshotsOfVolume(const VolInfo &volInfo, std::vector<VolSnapInfo> &snapList)
{
    INFOLOG("Enter demo getsnapshotofvolume");
    return SUCCESS;
}

int32_t DemoEngine::GetMachineMetadata(VMInfo &vmInfo)
{
    INFOLOG("Enter demo GetMachineMetadata");
    VolInfo vol;
    vol.m_uuid = "12345";
    vol.m_volSizeInBytes = 1;
    vmInfo.m_volList.push_back(vol);
    return SUCCESS;
}

int32_t DemoEngine::GetVolumesMetadata(const VMInfo &vmInfo,
    std::unordered_map<std::string, std::string> &volsMetadata)
{
    INFOLOG("Enter demo getvolumesmetadata");
    return SUCCESS;
}

int32_t DemoEngine::GetVolumeHandler(const VolInfo &volInfo, std::shared_ptr<VolumeHandler> &volHandler)
{
    INFOLOG("Enter demo GetVolumeHandler");
    std::shared_ptr<DemoVolumeHandler> DemoVolHandler =
        std::make_shared<DemoVolumeHandler>(GetJobHandle(), volInfo, m_jobId, m_subJobId);
    volHandler = DemoVolHandler;
    return SUCCESS;
}

int32_t DemoEngine::DetachVolume(const VolInfo &volObj)
{
    INFOLOG("Enter demo detachvolume");
    return SUCCESS;
}

int32_t DemoEngine::AttachVolume(const VolInfo &volObj)
{
    INFOLOG("Enter demo attachvolume");
    return SUCCESS;
}

int32_t DemoEngine::DeleteVolume(const VolInfo &volObj)
{
    INFOLOG("Enter demo deletevolume");
    return SUCCESS;
}

int32_t DemoEngine::ReplaceVolume(const VolInfo &volObj)
{
    INFOLOG("Enter demo replacevolume");
    return SUCCESS;
}

// machine
int32_t DemoEngine::CreateMachine(VMInfo &vmInfo)
{
    INFOLOG("Enter demo createmachine");
    return SUCCESS;
}

int32_t DemoEngine::DeleteMachine(const VMInfo &vmInfo)
{
    INFOLOG("Enter demo deletemachine");
    return SUCCESS;
}

int32_t DemoEngine::RenameMachine(const VMInfo &vmInfo, const std::string &newName)
{
    INFOLOG("Enter demo renamemachine");
    return SUCCESS;
}

int32_t DemoEngine::PowerOnMachine(const VMInfo &vmInfo)
{
    INFOLOG("Enter poweronmachine");
    return SUCCESS;
}

int32_t DemoEngine::PowerOffMachine(const VMInfo &vmInfo)
{
    INFOLOG("Enter poweroffmachine");
    return SUCCESS;
}

// scheduler
int32_t DemoEngine::AllowBackupInLocalNode(const AppProtect::BackupJob& job, int32_t &errorCode)
{
    INFOLOG("Enter demo AllowBackupInLocalNode");
    return SUCCESS;
}

int32_t DemoEngine::AllowBackupSubJobInLocalNode(const AppProtect::BackupJob &job,
    const AppProtect::SubJob &subJob, int32_t &errorCode)
{
    INFOLOG("Enter demo AllowBackupSubJobInLocalNode");
    return SUCCESS;
}

int32_t DemoEngine::AllowRestoreInLocalNode(const AppProtect::RestoreJob& job, int32_t &errorCode)
{
    INFOLOG("Enter demo AllowRestoreInLocalNode");
    return SUCCESS;
}

int32_t DemoEngine::AllowRestoreSubJobInLocalNode(const AppProtect::RestoreJob& job,
    const AppProtect::SubJob& subJob, int32_t &errorCode)
{
    INFOLOG("Enter demo AllowRestoreSubJobInLocalNode");
    return SUCCESS;
}

int32_t DemoEngine::CheckBeforeBackup()
{
    INFOLOG("Enter demo checkbeforebackup");
    return SUCCESS;
}

int32_t DemoEngine::CheckBeforeRecover(const VMInfo &vmObj)
{
    INFOLOG("Enter demo checkBeforeRecover");
    return SUCCESS;
}

int32_t DemoEngine::CheckBackupJobType(const VirtPlugin::JobTypeParam& jobTypeParam, bool& checkRet)
{
    INFOLOG("Enter demo checkbackupjobtype");
    return SUCCESS;
}

int32_t DemoEngine::CheckBeforeMount()
{
    INFOLOG("Enter demo checkBeforeMount");
    return SUCCESS;
}

int32_t DemoEngine::CheckBeforeUnmount()
{
    INFOLOG("Enter demo checkBeforeUnmount");
    return SUCCESS;
}

int32_t DemoEngine::CreateVolume(const VolInfo &backupVol, const std::string &volMetaData,
    const std::string &vmMoRef, const DatastoreInfo &storage, VolInfo &newVol)
{
    INFOLOG("Enter demo createVolume");
    return SUCCESS;
}

int32_t DemoEngine::CancelLiveMount(const VMInfo &liveVm)
{
    INFOLOG("Enter demo cancellivemount");
    return SUCCESS;
}

int32_t DemoEngine::CreateLiveMount(const VMInfo &copyVm, VMInfo &newVm)
{
    INFOLOG("Enter demo createlivemount");
    return SUCCESS;
}

int32_t DemoEngine::GenVolPair(VMInfo &vmObj, const VolInfo &copyVol, const ApplicationResource &targetVol,
    VolMatchPairInfo &volPairs)
{
    INFOLOG("Enter demo genvolpair");
    return SUCCESS;
}

void DemoEngine::DiscoverApplications(std::vector<Application>& returnValue, const std::string& appType)
{
    INFOLOG("Enter demo discoverapplications");
    return;
}

void DemoEngine::CheckApplication(ActionResult &returnValue, const ApplicationEnvironment &appEnv,
    const AppProtect::Application &application)
{
    INFOLOG("Enter demo checkapplication");
    return;
}

void DemoEngine::ListApplicationResource(std::vector<ApplicationResource>& returnValue,
    const ApplicationEnvironment& appEnv, const Application& application, const ApplicationResource& parentResource)
{
    INFOLOG("Enter demo listapplicationresource");
    return;
}

void DemoEngine::DiscoverHostCluster(ApplicationEnvironment& returnEnv, const ApplicationEnvironment& appEnv)
{
    INFOLOG("Enter demo discoverhostcluster");
    return;
}


void DemoEngine::DiscoverAppCluster(ApplicationEnvironment& returnEnv, const ApplicationEnvironment& appEnv,
    const Application& application)
{
    INFOLOG("Enter demo discoverappcluster");
    return;
}
}