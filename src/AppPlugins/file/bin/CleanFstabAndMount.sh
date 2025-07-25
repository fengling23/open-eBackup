#!/bin/bash
SCRIPT_NAME="${0##*/}"
SCRIPT_PATH=$(cd $(dirname $0); pwd)
if [ -z "$DATA_BACKUP_AGENT_HOME" ]; then
    echo "The environment variable: DATA_BACKUP_AGENT_HOME is empty."
    DATA_BACKUP_AGENT_HOME=${SCRIPT_PATH%/DataBackup/ProtectClient*};
    export DATA_BACKUP_AGENT_HOME
    echo "Set DATA_BACKUP_AGENT_HOME: ${DATA_BACKUP_AGENT_HOME}"
fi
if [ ! -d $DATA_BACKUP_AGENT_HOME ];then
    echo "Agent home dir do not exist"
    exit 1
fi
LOG_FILE=${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/slog/Plugins/FilePlugin/file_plugin.log
function LOG()
{
    if [ ! -z "$LOG_FILE" ]; then
        local dirName=$(dirname "$LOG_FILE")
        mkdir -p $dirName

        if [ -f "$LOG_FILE" ]; then
            local logSize=$(stat -c "%s" "$LOG_FILE")
            if [ $logSize -gt 10485760 ]; then
                mv ${LOG_FILE} ${LOG_FILE}.old
                touch $LOG_FILE
            fi
        fi
    fi

    local log_level=$1
    local log_content=$2
    local log_time=$(date +"%Y-%m-%d %H:%M:%S")
    echo -e "[${log_time}][${log_level}][ ${log_content} ][$$][${SCRIPT_NAME}][$(whoami)]" | tee -a "$LOG_FILE"
    return 0
}
# 备份 /etc/fstab 文件以防万一
cp -f  /etc/fstab /tmp/fstab

# 使用 sed 删除包含 '/bmr_os_restore' 的行
sed -i '/\/bmr_os_restore/d' /etc/fstab
if [ $? == 0 ]; then
	LOG "INFO" "Delete the line contained /bmr_os_restore in /etc/fstab successfully"
else
	LOG "ERROR" "Failed to delete /bmr_os_restore in /etc/fstab"
fi

# 输出修改后的 /etc/fstab 文件内容
echo "Updated /etc/fstab:"
cat -n /etc/fstab

#lsblk -b -o MOUNTPOINT -l | grep /bmr_os_restore > 
# 查找包含 /bmr_os_restore 的挂载点并遍历卸载
for mount_point in $(mount | grep '/bmr_os_restore' | awk '{print $3}'); do
    echo "Attempting to unmount: $mount_point"
    
    # 尝试卸载该挂载点
    umount -lf "$mount_point"
    
    # 检查卸载是否成功
    if [ $? -eq 0 ]; then
        echo "Successfully unmounted: $mount_point"
        LOG "INFO" "Successfully unmounted: $mount_point"
    else
        echo "Failed to unmount: $mount_point"
        LOG "ERROR" "Failed to unmount: $mount_point"
    fi
done

