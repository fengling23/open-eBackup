#include "DemoBackup.h"

#include <thread>
#include <sstream>   // 如果要把 thread::id 转成字符串
#include "define/Types.h"
#include "PluginUtilities.h"
#include "config_reader/ConfigIniReader.h"
#include "common/Path.h"
#include "ShareResourceManager.h"
#include "PluginConstants.h"
#include "native/FileSystemAPI.h"

namespace {
    const int SUCCESS = 1;
    constexpr uint32_t SUBJOB_TYPE_DATACOPY_DEMO = 1;
}

namespace FilePlugin {

DemoBackup::DemoBackup()
{
    // std::this_thread::get_id() 不是整数，不能用 %llu 直接打印
    std::ostringstream oss; 
    oss << std::this_thread::get_id();
    INFOLOG("Construct DemoBackup tid=%s", oss.str().c_str());
}

DemoBackup::~DemoBackup()
{
    std::ostringstream oss; 
    oss << std::this_thread::get_id();
    INFOLOG("Destruct DemoBackup tid=%s", oss.str().c_str());
}

EXTER_ATTACK int DemoBackup::CheckBackupJobType()
{
    INFOLOG("check BackupJobType");
    SetJobToFinish();
    return SUCCESS;
}

EXTER_ATTACK int DemoBackup::PrerequisiteJob()
{
    INFOLOG("                                      ");
    INFOLOG("**************************************");
    INFOLOG("*  Enter DemoBackup PrerequisiteJob  *");
    INFOLOG("**************************************");
    INFOLOG("                                      ");
    ReportJobDetails({JobLogLevel::TASK_LOG_INFO, SubJobStatus::COMPLETED, PROGRESS100});
    SetJobToFinish();
    return SUCCESS;
}

EXTER_ATTACK int DemoBackup::GenerateSubJob()
{
    INFOLOG("                                     ");
    INFOLOG("*************************************");
    INFOLOG("*  Enter DemoBackup GenerateSubJob  *");
    INFOLOG("*************************************");
    INFOLOG("                                     ");
    DemoBackupSubJob backupSubJob;
    if (!CreateBackupSubTask(backupSubJob, SUBJOB_TYPE_DATACOPY_DEMO)) {
        INFOLOG("DemoBackup GenerateSubJob failed");
        SetJobToFinish();
        return 0; // 或者返回你的错误码
    }
    ReportJobDetails({JobLogLevel::TASK_LOG_INFO, SubJobStatus::COMPLETED, PROGRESS100});
    SetJobToFinish();
    return SUCCESS;
}

EXTER_ATTACK int DemoBackup::ExecuteSubJob()
{
    INFOLOG("                                    ");
    INFOLOG("************************************");
    INFOLOG("*  Enter DemoBackup ExecuteSubJob  *");
    INFOLOG("************************************");
    INFOLOG("                                    ");
    ReportJobDetails({JobLogLevel::TASK_LOG_INFO, SubJobStatus::COMPLETED, PROGRESS100});
    SetJobToFinish();
    return SUCCESS;
}

EXTER_ATTACK int DemoBackup::PostJob()
{
    INFOLOG("                              ");
    INFOLOG("******************************");
    INFOLOG("*  Enter DemoBackup PostJob  *");
    INFOLOG("******************************");
    INFOLOG("                              ");
    ReportJobDetails({JobLogLevel::TASK_LOG_INFO, SubJobStatus::COMPLETED, PROGRESS100});
    SetJobToFinish();
    return SUCCESS;
}

bool DemoBackup::CreateBackupSubTask(DemoBackupSubJob& backupSubJob, uint32_t stage)
{
    SubJob subJob {};

    backupSubJob.volumeName="volumeName123";
    backupSubJob.volumePath="/path";
    backupSubJob.subTaskType = 2;

    std::string backupSubJobStr;
    if (!Module::JsonHelper::StructToJsonString(backupSubJob, backupSubJobStr)) {
        ERRLOG("Exit CreateBackupJobTask failed");
        return false;
    }

    m_backupJobPtr = std::dynamic_pointer_cast<AppProtect::BackupJob>(GetJobInfo()->GetJobInfo());

    std::string m_jobId = m_backupJobPtr->jobId;
    std::string subTaskName = "subTaskName123";
    subJob.__set_jobName(subTaskName);
    subJob.__set_jobPriority(20);
    subJob.__set_jobId(m_jobId);
    subJob.__set_jobType(SubJobType::BUSINESS_SUB_JOB);
    subJob.__set_policy(ExecutePolicy::LOCAL_NODE);
    subJob.__set_ignoreFailed(true);
    subJob.__set_jobInfo(backupSubJobStr);

    if (!CreateSubTask(subJob)) {
        ERRLOG("Exit CreateBackupSubTask failed.");
        return false;
    }
    return true;
}

} // namespace FilePlugin
