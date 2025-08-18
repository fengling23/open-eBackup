
#ifndef DEMO_COMMONSTRUCT_H
#define DEMO_COMMONSTRUCT_H

#include "JsonHelper.h"

namespace FilePlugin {

struct DemoBackupSubJob {
    std::string volumePath;
    std::string volumeName;
    int type {};
    uint32_t subTaskType {};  // CopyVolume
    std::string ext;          // any parameters required in future

    BEGIN_SERIAL_MEMEBER
    SERIAL_MEMBER_TO_SPECIFIED_NAME(volumePath, volumePath)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(volumeName, volumeName)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(subTaskType, subTaskType)
    SERIAL_MEMBER_TO_SPECIFIED_NAME(ext, ext)
    END_SERIAL_MEMEBER
};

};

#endif