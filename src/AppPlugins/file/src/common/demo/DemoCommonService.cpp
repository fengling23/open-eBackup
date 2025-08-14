#include "DemoCommonService.h"
#include <vector>


namespace FilePlugin {
DemoCommonService::DemoCommonService()
{
    INFOLOG("Using logger root path as default root path for failure recorder");
}


bool DemoCommonService::CreateSubTask(const SubJob &subJob)
{

    ActionResult ret;
    std::vector<SubJob> subJobList;
    subJobList.push_back(subJob);
    int retryTimes = SEND_ADDNEWJOB_RETRY_TIMES;
    JobService::AddNewJob(ret, subJobList);
    INFOLOG("AddNewJob ret code: %d", ret.code);
    return true;
}

}