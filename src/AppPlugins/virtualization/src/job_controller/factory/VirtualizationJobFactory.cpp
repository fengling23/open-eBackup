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
#include "VirtualizationJobFactory.h"
#include "client/ClientInvoke.h"
#include "job_controller/jobs/restore/RestoreJob.h"
#include "job_controller/jobs/restore/ArchiveRestoreJob.h"
#ifndef WIN32
#include "job_controller/jobs/livemount/LivemountJob.h"
#include "job_controller/jobs/livemount/CancelLivemountJob.h"
#include "job_controller/jobs/livemount/InstantRestoreJob.h"
#include "job_controller/jobs/delcopy/DelCopyJob.h"
#endif

namespace {
constexpr auto MODULE_NAME = "VirtualizationJobFactory";
const int32_t REPORT_JOB_TIMEOUT = 60;  // 单位:s
constexpr uint32_t KB_SIZE = 1024;
const int32_t NUM_2 = 2;
const int32_t NUM_3 = 3;
const int32_t NUM_100 = 100;
}

static std::once_flag g_jobReportThread;

namespace VirtPlugin {
VirtualizationJobFactory* VirtualizationJobFactory::GetInstance()
{
    static VirtualizationJobFactory instance;
    std::call_once(g_jobReportThread, [&]() {
        instance.InitReportThread();
        std::thread thread(&VirtualizationJobFactory::ReportJobStatus, &instance);
        thread.detach();
    });

    return &instance;
}

VirtualizationJobFactory::VirtualizationJobFactory()
{
    m_commonJobMap[static_cast<int>(JobType::BACKUP)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::BackupJob>,
            this, std::placeholders::_1));
    m_commonJobMap[static_cast<int>(JobType::RESTORE)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::RestoreJob>,
            this, std::placeholders::_1));
    m_commonJobMap[static_cast<int>(JobType::ARCHIVE_RESTORE)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::ArchiveRestoreJob>,
            this, std::placeholders::_1));
    m_commonJobMap[static_cast<int>(JobType::CHECK_COPY)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::VerifyJob>,
            this, std::placeholders::_1));
#ifndef WIN32
    m_commonJobMap[static_cast<int>(JobType::LIVEMOUNT)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::LivemountJob>,
            this, std::placeholders::_1));
    m_commonJobMap[static_cast<int>(JobType::CANCELLIVEMOUNT)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::CancelLivemountJob>,
            this, std::placeholders::_1));
    m_commonJobMap[static_cast<int>(JobType::INSTANT_RESTORE)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::InstantRestoreJob>,
            this, std::placeholders::_1));
    m_commonJobMap[static_cast<int>(JobType::DELCOPY)] =
        JobFunc(std::bind(&VirtualizationJobFactory::CreateFactoryJob<VirtPlugin::DelCopyJob>,
            this, std::placeholders::_1));
#endif
}

VirtualizationJobFactory::~VirtualizationJobFactory()
{
    INFOLOG("VirtualizationJ job factory destructor.");
    m_exitFlag = true;
    for (int i = 0; i < m_workerNum; ++i) {
        JobReportRequest request;
        AddJobReportRequest(request);   // wakeup all worker thread to exit.
    }

    for (std::shared_ptr<std::thread> worker : m_workers) {
        if (worker) {
            worker->join();
        }
    }
    INFOLOG("VirtualizationJ job factory destructor end.");
}

std::shared_ptr<BasicJob> VirtualizationJobFactory::CreateJob(
    const std::shared_ptr<JobCommonInfo>& jobInfo, JobType jobType)
{
    if (jobInfo == nullptr) {
        ERRLOG("No jobInfo provided, null pointer.");
        return nullptr;
    }
    uint64_t mapKey = static_cast<int>(jobType);
    DBGLOG("Virtualization plugin create job, jobType: %llu", mapKey);
    if (m_commonJobMap.find(mapKey) == m_commonJobMap.end()) {
        ERRLOG("No such operation in map, create job failed");
        return nullptr;
    }
    if (jobType == JobType::RESTORE) {
        auto restorePara = std::dynamic_pointer_cast<AppProtect::RestoreJob>(jobInfo->GetJobInfo());
        // 从repo中拿到protocol的值 s3恢复:2
        for (const auto& copy : restorePara->copies) {
            for (const auto& repo : copy.repositories) {
                mapKey = (repo.protocol == RepositoryProtocolType::type::S3) ?
                    static_cast<int>(JobType::ARCHIVE_RESTORE) : static_cast<int>(jobType);
            }
        }
    }
    auto func = m_commonJobMap[mapKey];
    auto jobPtr = func(jobInfo);
    if (jobPtr == nullptr) {
        ERRLOG("create job failed");
        return nullptr;
    }
    // 将正在运行任务对象添加到vec中，用于定时上报状态
    std::lock_guard<std::mutex> lock(m_mutex);
    m_vecJobPtr.push_back(jobPtr);

    return jobPtr;
}

template<typename T>
std::shared_ptr<BasicJob> VirtualizationJobFactory::CreateFactoryJob(std::shared_ptr<JobCommonInfo> jobInfo)
{
    auto job = std::make_shared<T>();
    job->SetJobInfo(jobInfo);
    return job;
}

void VirtualizationJobFactory::InitReportThread()
{
    m_workerNum = Module::ConfigReader::getUint("General", "ReportThreadNum");
    m_queueSize = Module::ConfigReader::getUint("General", "ReportQueueSize");
    DBGLOG("Report thread num: %u, queue size: %u", m_workerNum, m_queueSize);
    for (uint32_t i = 0; i < m_workerNum; ++i) {
        std::shared_ptr<std::thread> woker = std::make_shared<std::thread>(
            std::bind(&VirtualizationJobFactory::CheckThreadReport, this));
        if (woker == nullptr) {
            ERRLOG("Create CheckThreadReport failed.");
            return;
        }
        m_workers.push_back(woker);
    }
}

void VirtualizationJobFactory::AddJobReportRequest(const JobReportRequest& request)
{
    // producer
    std::unique_lock<std::mutex> lock(m_requestMtx);
    m_producerCond.wait(lock, [this] { return (m_requestQueue.size() < m_queueSize); });
    m_requestQueue.push_back(request);

    m_consumerCond.notify_one();
}

JobReportRequest VirtualizationJobFactory::GetJobReportRequest()
{
    // consumer
    std::unique_lock<std::mutex> lock(m_requestMtx);

    m_consumerCond.wait(lock, [this] { return !m_requestQueue.empty(); });

    JobReportRequest request = m_requestQueue.front();
    m_requestQueue.pop_front();

    m_producerCond.notify_one();
    return request;
}

void VirtualizationJobFactory::CheckThreadReport()
{
    INFOLOG("Enter CheckThreadReport.");
    ActionResult result;
    while (!m_exitFlag) {
        JobReportRequest request = GetJobReportRequest();
        {
            std::lock_guard<std::mutex> lock(m_uncompletedRequestMtx);
            m_uncompletedRequest[request.parentId + request.subJobId] = request;
        }
        result = ReportLog2Agent(request.parentId, request.subJobId, request.completedDataSize, request.totalSize,
            request.jobStatus);
        {
            std::lock_guard<std::mutex> lock(m_uncompletedRequestMtx);
            m_uncompletedRequest.erase(request.parentId + request.subJobId);
        }
        // 任务状态为已完成、失败、中止时，上报结果成功的情况下，从任务列表中删除任务，后续不再上报任务状态
        if (result.code == SUCCESS && (request.jobStatus == SubJobStatus::type::COMPLETED ||
            request.jobStatus == SubJobStatus::type::FAILED || request.jobStatus == SubJobStatus::type::ABORTED)) {
            std::string jobId = request.subJobId.empty() ? request.parentId : request.subJobId;
            RemoveFinishJob(jobId);
        }
    }
    INFOLOG("Exit CheckThreadReport.");
}

void VirtualizationJobFactory::ReportJobStatus()
{
    int32_t dontReportCount = 0;
    int32_t uncompleteRequestSize = 0;
    while (true) {
        // 不在继续往上报请求队列添加新请求的两个条件
        // 1.未完成的请求队列中还有任务；
        // 2.连续没有上报任务的次数小于3次，即没有新上报的时间少于3分钟
        {
            std::lock_guard<std::mutex> lock(m_uncompletedRequestMtx);
            uncompleteRequestSize = m_uncompletedRequest.size();
        }
        if (uncompleteRequestSize != 0 && dontReportCount < NUM_2) {
            INFOLOG("There are still %d job report requests.", uncompleteRequestSize);
            std::this_thread::sleep_for(std::chrono::seconds(REPORT_JOB_TIMEOUT));
            dontReportCount++;
            continue;
        }
        dontReportCount = 0;
        std::map<std::string, JobReportRequest> requestMap;
        {
            // 重新将未上报完成的请求添加到上报队列中，然后清空未上报队列
            std::lock_guard<std::mutex> lock(m_uncompletedRequestMtx);
            for (const auto &it : m_uncompletedRequest) {
                requestMap[it.first] = it.second;
            }
            m_uncompletedRequest.clear();
        }
        {
            std::lock_guard<std::mutex> lock(m_mutex);
            for (const auto &jobPtr : m_vecJobPtr) {
                std::shared_ptr<VirtualizationBasicJob> virJobPtr =
                    dynamic_pointer_cast<VirtualizationBasicJob>(jobPtr);
                if (virJobPtr->GetParentJobId().empty() && virJobPtr->GetSubJobId().empty()) {
                    continue;
                }
                JobReportRequest request;
                request.parentId = virJobPtr->GetParentJobId();
                request.subJobId = virJobPtr->GetSubJobId();
                request.completedDataSize = virJobPtr->m_completedDataSize / KB_SIZE;
                request.totalSize = virJobPtr->m_totalVolumeSize;
                request.jobStatus = virJobPtr->GetJobStatus();
                requestMap[request.parentId + request.subJobId] = request;
            }
        }
        for (const auto &it : requestMap) {
            JobReportRequest request = it.second;
            INFOLOG("Begin report job status. parentId:%s, subjobId:%s, completed data size %llu, total size %llu",
                    request.parentId.c_str(), request.subJobId.c_str(), request.completedDataSize, request.totalSize);
            AddJobReportRequest(request);
        }
        requestMap.clear();

        std::this_thread::sleep_for(std::chrono::seconds(REPORT_JOB_TIMEOUT));
    }
}

ActionResult  VirtualizationJobFactory::ReportLog2Agent(const std::string &parentId, const std::string &subJobId,
    const uint64_t &completedDataSize, const uint64_t &totalSize, const SubJobStatus::type &jobStatus)
{
    SubJobDetails subJobDetails;
    std::vector<LogDetail> logDetailList;
    ActionResult result;
    LogDetail logDetail {};
    uint32_t progress = 0;
    if (totalSize != 0 && completedDataSize * KB_SIZE <= totalSize) {
        progress = completedDataSize * KB_SIZE * NUM_100 / totalSize;
    }
    VirtPlugin::ReportLog2AgentParam param = {
        subJobDetails, result, logDetailList, logDetail, progress, completedDataSize, jobStatus
    };

    param.subJobDetails.__set_jobId(parentId);
    if (subJobId != "") {
        param.subJobDetails.__set_subJobId(subJobId);
    }
    param.subJobDetails.__set_jobStatus(param.curJobstatus);
    param.subJobDetails.__set_logDetail(param.logDetailList);
    param.subJobDetails.__set_dataSize(completedDataSize);
    
    DBGLOG("report job=[%s], subJobId=[%s], jobStatus=[%d].", param.subJobDetails.jobId.c_str(),
        param.subJobDetails.subJobId.c_str(), param.curJobstatus);

    JobService::ReportJobDetails(param.returnValue, param.subJobDetails);
    param.logDetailList.clear();
    param.logDetail.__set_description("");
    return param.returnValue;
}

void VirtualizationJobFactory::RemoveFinishJob(const std::string &jobId)
{
    std::lock_guard<std::mutex> lock(m_mutex);
    auto jobPtr = m_vecJobPtr.begin();
    for (; jobPtr != m_vecJobPtr.end();) {
        if ((*jobPtr)->GetJobId() == jobId || (*jobPtr)->GetParentJobId() == jobId) {
            INFOLOG("Begin remove job vec. jobId: %s, subJobId: %s.",
                (*jobPtr)->GetParentJobId().c_str(), (*jobPtr)->GetJobId().c_str());
            jobPtr = m_vecJobPtr.erase(jobPtr);
            continue;
        }
        jobPtr++;
    }
}
}