#ifndef DEMO_COMMONSERVICE_H
#define DEMO_COMMONSERVICE_H

#include <tuple>
#include <string>
#include <vector>
#include <cstdint>
#include <atomic>

/* Plugin include */
#include "BasicJob.h"
#include "ClientInvoke.h"
#include "ErrorCode.h"
#include "PluginConstants.h"
#include "VolumeCommonStruct.h"
#include "ShareResourceManager.h"
#include "PluginTypes.h"
/* Module include path */
#include "File.h"
#include "Snowflake.h"
#include "Utils.h"
#include "system/System.hpp"

/* Backup included path */
#include "BackupMgr.h"
#include "ScanMgr.h"
#include "VolumeProtector.h"

namespace FilePlugin {


class DemoCommonService : public BasicJob {
public:
    DemoCommonService();
    virtual ~DemoCommonService() {};
    virtual int PrerequisiteJob() = 0;
    virtual int GenerateSubJob() = 0;
    virtual int ExecuteSubJob() = 0;
    virtual int PostJob() = 0;

protected:
    bool CreateSubTask(const SubJob &subJob);

    template<typename... Args>
    void ReportJobDetailsWithLabelAndErrcode(
        const std::tuple<JobLogLevel::type, SubJobStatus::type, int>& reportInfo,
        std::string logLabel, int64_t errCode, Args&&... logArgs)
    {
        SubJobDetails subJobDetails;
        LogDetail logDetail {};
        std::vector<LogDetail> logDetailList;
        ActionResult result;
        SubJobStatus::type jobStatus = std::get<1>(reportInfo);
        if (IsAbortJob() && jobStatus == SubJobStatus::RUNNING) {
            INFOLOG("Job is aborted, force change jobStatus to aborting");
            jobStatus = SubJobStatus::ABORTING;
            logLabel = "";
        }
        AddLogDetail(logDetail, logLabel, std::get<0>(reportInfo), std::forward<Args>(logArgs)...);
        AddErrCode(logDetail, errCode);
        logDetail.__set_additionalDesc(std::vector<std::string>{m_errMsg});
        if (m_dataSize != 0) {
            subJobDetails.__set_dataSize(m_dataSize);
        }
        INFOLOG("Enter ReportJobDetails: jobId: %s, subJobId: %s, jobStatus: %d, logLabel: %s, errCode: %d, errMsg: %s, speed: %d",
                m_jobId.c_str(), m_subJobId.c_str(), static_cast<int>(jobStatus), logLabel.c_str(),
                errCode, m_errMsg.c_str(), m_jobSpeed);
        constexpr uint8_t index2 = 2;
        REPORT_LOG2AGENT(subJobDetails, result, logDetailList, logDetail,
                         std::get<index2>(reportInfo), m_jobSpeed, jobStatus);
        if (result.code != Module::SUCCESS) {
            ERRLOG("ReportJobDetails failed, jobId: %s, subJobId: %s, errCode: %d",
                  m_jobId.c_str(), m_subJobId.c_str(), result.code);
        }
        INFOLOG("Exit ReportJobDetails: jobId: %s, subJobId: %s, jobStatus: %d, logLabel: %s, errCode: %d",
                m_jobId.c_str(), m_subJobId.c_str(), static_cast<int>(jobStatus), logLabel.c_str(), errCode);
    }

    template<typename... Args>
    void ReportJobDetails(
        const std::tuple<JobLogLevel::type, SubJobStatus::type, int>& reportInfo, 
        Args&&... logArgs)
    {
        ReportJobDetailsWithLabelAndErrcode(reportInfo, "", INITIAL_ERROR_CODE, std::forward<Args>(logArgs)...);
    }

    BackupStats m_backupStats;
    uint64_t m_curProcess = 0;
    std::string m_subJobId;
    std::atomic<int> m_jobProgress {0};
    /* Data size copied to destination in KB for subjob */
    std::atomic<double> m_dataSize {0.0};
    uint32_t m_jobSpeed = 0;
    std::string m_jobCtrlPhase;
    /* 插件配置文件读写锁 */
    static std::mutex m_pluginAtrributeJsonFileMutex;
    int m_errCode = 0;
    std::string m_errMsg {};

};

} // namespace FilePlugin
#endif // DEMO_COMMONSERVICE_H
