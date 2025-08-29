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
#ifndef APPPLUGINS_VIRTUALIZATION_DEMOENGINE_H
#define APPPLUGINS_VIRTUALIZATION_DEMOENGINE_H
#include "log/Log.h"
#include "common/cert_mgr/CertMgr.h"
#include "common/uuid/Uuid.h"
#include "common/utils/Utils.h"
#include "curl_http/HttpStatus.h"
#include "job_controller/jobs/backup/BackupJob.h"
#include "protect_engines/ProtectEngine.h"
#include "repository_handlers/factory/RepositoryFactory.h"

using namespace VirtPlugin;

namespace DemoPlugin {

class DemoEngine : public ProtectEngine {
public:
    DemoEngine()
    {
    }
    explicit DemoEngine(std::shared_ptr<VirtPlugin::JobHandle> &m_jobHandle,
        std::string jobId, std::string subJobId) : ProtectEngine(m_jobHandle, jobId, subJobId)
    {
    }

    ~DemoEngine() {}
    int32_t PreHook(const ExecHookParam &para) override;
    int32_t PostHook(const ExecHookParam &para) override;
    // snapshot
    int32_t CreateSnapshot(SnapshotInfo &snapshot, std::string &errCode) override;
    int32_t DeleteSnapshot(const SnapshotInfo &snapshot) override;
    int32_t QuerySnapshotExists(SnapshotInfo &snapshot) override;
    int32_t GetSnapshotsOfVolume(const VolInfo &volInfo, std::vector<VolSnapInfo> &snapList) override;
    // meta and handle
    int32_t GetMachineMetadata(VMInfo &vmInfo) override;
    int32_t GetVolumesMetadata(const VMInfo &vmInfo,
                               std::unordered_map<std::string, std::string> &volsMetadata) override;
    int32_t GetVolumeHandler(const VolInfo &volInfo, std::shared_ptr<VolumeHandler> &volHandler) override;
    // volume
    int32_t CreateVolume(const VolInfo &backupVol, const std::string &volMetaData,
        const std::string &vmMoRef, const DatastoreInfo &storage, VolInfo &newVol) override;
    int32_t DetachVolume(const VolInfo &volObj) override;
    int32_t AttachVolume(const VolInfo &volObj) override;
    int32_t DeleteVolume(const VolInfo &volObj) override;
    int32_t ReplaceVolume(const VolInfo &volObj) override;
    // machine
    int32_t CreateMachine(VMInfo &vmInfo) override;
    int32_t DeleteMachine(const VMInfo &vmInfo) override;
    int32_t RenameMachine(const VMInfo &vmInfo, const std::string &newName) override;
    // 支持指定主机开机，主机UUID通过application.id传入;
    int32_t PowerOnMachine(const VMInfo &vmInfo) override;
    int32_t PowerOffMachine(const VMInfo &vmInfo) override;
    // scheduler
    int32_t AllowBackupInLocalNode(const AppProtect::BackupJob& job, int32_t &errorCode) override;
    int32_t AllowBackupSubJobInLocalNode(const AppProtect::BackupJob &job,
                                         const AppProtect::SubJob &subJob, int32_t &errorCode) override;
    int32_t AllowRestoreInLocalNode(const AppProtect::RestoreJob& job, int32_t &errorCode) override;
    int32_t AllowRestoreSubJobInLocalNode(const AppProtect::RestoreJob& job,
                                          const AppProtect::SubJob& subJob, int32_t &errorCode) override;
    // check
    int32_t CheckBeforeBackup() override;
    int32_t CheckBeforeRecover(const VMInfo &vmObj) override;
    int32_t CheckBackupJobType(const VirtPlugin::JobTypeParam& jobTypeParam, bool& checkRet) override;
    int32_t CheckBeforeMount() override;
    int32_t CheckBeforeUnmount() override;
    int32_t CancelLiveMount(const VMInfo &liveVm) override;
    int32_t CreateLiveMount(const VMInfo &copyVm, VMInfo &newVm) override;

    int32_t GenVolPair(VMInfo &vmObj, const VolInfo &copyVol, const ApplicationResource &targetVol,
        VolMatchPairInfo &volPairs) override;
    void DiscoverApplications(std::vector<Application>& returnValue, const std::string& appType) override;
    void CheckApplication(ActionResult &returnValue, const ApplicationEnvironment &appEnv,
        const AppProtect::Application &application) override;
    void ListApplicationResource(std::vector<ApplicationResource>& returnValue, const ApplicationEnvironment& appEnv,
        const Application& application, const ApplicationResource& parentResource) override;
    void ListApplicationResourceV2(ResourceResultByPage& page, const ListResourceRequest& request) override;
    // cluster
    void DiscoverHostCluster(ApplicationEnvironment& returnEnv, const ApplicationEnvironment& appEnv) override;
    void DiscoverAppCluster(ApplicationEnvironment& returnEnv, const ApplicationEnvironment& appEnv,
        const Application& application) override;
};
}
#endif // APPPLUGINS_VIRTUALIZATION_DEMOENGINE_H