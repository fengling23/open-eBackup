#ifndef FILEPLUGIN_DEMOBACKUP_H
#define FILEPLUGIN_DEMOBACKUP_H

#include <string>
#include <cstdint>
#include <tuple>
#include <vector>
#include <memory>
// 这些根据工程实际调整：基类与用到的类型要有声明/定义

#include "DemoCommonService.h"
#include "DemoCommonStruct.h"
#include "constant/Defines.h"
#include "VolumeProtector.h"
namespace FilePlugin {

class DemoBackup : public DemoCommonService {
public:
    DemoBackup();
    ~DemoBackup();

    EXTER_ATTACK int CheckBackupJobType();
    EXTER_ATTACK int PrerequisiteJob() override;
    EXTER_ATTACK int GenerateSubJob() override;
    EXTER_ATTACK int ExecuteSubJob() override;
    EXTER_ATTACK int PostJob() override;

private:
    bool CreateBackupSubTask(DemoBackupSubJob& backupSubJob, uint32_t stage);
    std::shared_ptr<AppProtect::BackupJob> m_backupJobPtr { nullptr };

};

} // namespace FilePlugin

#endif // FILEPLUGIN_DEMOBACKUP_H
