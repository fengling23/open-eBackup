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

umask 0027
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

sysInfoPath=${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/slog/Plugins/FilePlugin/sys_info
mkdir -p $sysInfoPath
if [ -d $sysInfoPath ]; then
    LOG "INFO" "create sysInfoPath success"
else
    LOG "ERROR" "Failed to create sysInfoPath"
fi
rm -rf $sysInfoPath/*
if [ $? == 0 ]; then
    LOG "INFO" "Clean sysinfo dir successfully"
else
    LOG "ERROR" "Failed to Clean sysinfo dir"
    exit 1;
fi

mntSysInfoPath=$1
if [ -z ${mntSysInfoPath} ]; then
    LOG "ERROR" "Need set mnt system info path."
    exit 1;
fi

mntSysInfoPath=`readlink -f ${mntSysInfoPath}`
LOG "INFO" "System related information will be saved in ${mntSysInfoPath}"

parted -l -s > ${sysInfoPath}/partitions_parted
if [ $? == 0 ]; then
    LOG "INFO" "Execute the parted -l -s command successfully, save to file partitions_parted"
else
    LOG "ERROR" "Failed to execute parted -l command"
    exit 1;
fi

fdisk -l > ${sysInfoPath}/partitions_fdisk
if [ $? == 0 ]; then
    LOG "INFO" "Execute the fdisk -l command successfully, save to file partitions_fdisk"
else
    LOG "ERROR" "Failed to execute fdisk -l command"
    exit 1;
fi

# 内核版本小于3.2时使用blkid获取lvm信息
if [ $(uname -r | cut -d. -f1) -lt 3 ] || [ $(uname -r | cut -d. -f1) -eq 3 -a $(uname -r | cut -d. -f2) -lt 1 ]; then
    blkid -o list | grep /dev/mapper/ | grep -v "\-snap" | awk '{print $1,$2}' > ${sysInfoPath}/lv_fsType
else
    lsblk -p -l -o NAME,TYPE,FSTYPE | grep -v "\-snap" | awk '$2=="lvm" {print $1,$3}' > ${sysInfoPath}/lv_fsType
fi
if [ $? == 0 ]; then
    LOG "INFO" "Get fsTypes of lvs successfully, save to file lv_fsType/"
else
    LOG "ERROR" "Failed to get fsTypes of lvs"
    exit 1;
fi

# 获取磁盘信息
> "${sysInfoPath}/blk_disk"
# 过滤掉loop设备
lsblk -l -b -d -n -o NAME,SIZE,MAJ:MIN | grep -v pmem | \
while read -r name size majmin; do
# 获取 major 号
    major=$(echo "$majmin" | cut -d: -f1)

# 检查 major 号是否为3,8,9,252,253,259
    if [[ "$major" =~ ^(3|8|9|252|253|259)$ ]]; then
# 检查设备是否存在
        if [ -e "/dev/$name" ]; then
            echo "/dev/$name $size" >> ${sysInfoPath}/blk_disk
        fi
    fi
done
if [ $? == 0 ]; then
    LOG "INFO" "Execute the lsblk command successfully, saved to file blk_disk"
else
    LOG "ERROR" "Failed to execute lsblk -l -b -o NAME,TYPE,SIZ command"
    exit 1;
fi

# only support backup partition type in (gpt, msdos)
while read line; do
    devname=$(echo $line | awk '{print $1}')
    if [ -n "$devname" ]; then
        disk_type=`LANG=C parted -s ${devname} print | grep "Partition Table:" | awk -F ':' '{print $2}' | awk '$1=$1'`
        partition_file="partition_"`echo ${devname} | sed 's/\//_/g'`
        if [ ${disk_type} == "msdos" ]; then
            sfdisk -d ${devname} > ${sysInfoPath}/"dos_"${partition_file}
            LOG "INFO" "Save ${devname} partition to file dos_${partition_file}"
        elif [ ${disk_type} == "gpt" ]; then
            sgdisk --backup=${sysInfoPath}/"gpt_"${partition_file} ${devname}
            LOG "INFO" "Save ${devname} partition to file gpt_${partition_file}"
        else
            LOG "WARNING" "${devname} partition type is ${disk_type}, but only support (gpt, msdos)"
        fi
    fi
done < ${sysInfoPath}/blk_disk

lsblk -b -o NAME,FSTYPE,MOUNTPOINT,UUID -l | grep /boot | awk '$1="/dev/"$1' > ${sysInfoPath}/boot_part
if [ $? == 0 ]; then
    LOG "INFO" "Execute the lsblk command successfully, saved to file boot_part"
else
    LOG "ERROR" "Failed to execute lsblk -b -o NAME,TYPE,FSTYPE,MOUNTPOINT,SIZE -l command"
    exit 1;
fi

# 获取非lvm信息
> ${sysInfoPath}/non_lv_fsType
lsblk -b -o NAME,FSTYPE,MOUNTPOINT,UUID -l | grep -E "xfs|ext2|ext3|ext4|btrfs|vfat|fat32|swap" \
| grep -v "/boot" | while read line; do

    name=$(echo $line | awk '{print $1}')
# 使用 /dev/ 检查设备是否为lvm类型
    if [ -e "/dev/$name" ]; then
        echo $line | awk -v devname="/dev/$name" '{ $1=devname; print }' >> ${sysInfoPath}/non_lv_fsType
    fi
done
# $? == 1 表示本身系统没有除/boot以外的非lvm卷，读到的内容为空，视为成功执行
if [ $? == 0 ] || [ $? == 1 ]; then
    LOG "INFO" "Execute the lsblk command successfully, saved to file non_lv_fsType"
else
    LOG "ERROR" "Failed to execute lsblk -b -o NAME,TYPE,FSTYPE,MOUNTPOINT,SIZE -l command"
    exit 1;
fi

# fstab 可能不存在初始挂载的文件系统
if [ -e "/etc/fstab" ]; then
    cat /etc/fstab > ${sysInfoPath}/fstab
    if [ $? == 0 ]; then
        LOG "INFO" "Save /etc/fstab to file fstab"
    else
        LOG "ERROR" "Failed to execute command: cat /etc/fstab"
        exit 1;
    fi
fi

# 处理临时挂载点，以UUID标识
> ${sysInfoPath}/tmp_fstab
lsblk -b -o NAME,UUID,MOUNTPOINT,FSTYPE -l | grep -E "xfs|ext2|ext3|ext4|btrfs|vfat|fat32" \
| grep -v "/boot" | awk '$4 != ""' | while read line; do
    name=$(echo $line | awk '{print $1}')
    uuid=$(echo $line | awk '{print $2}')
# su11--exclude
    if [[ $uuid == *"dm-"* ]]; then
        line=$(echo $line | awk '{ $2=""; print $0 }')
    fi
# UUID,MOUNTPOINT,FSTYPE
    line=$(echo $line | awk '{ $1=""; print $0 }')
# 使用 /dev/ 检查设备是否为lvm类型
    if [ -e "/dev/$name" ]; then
        modified_line=$(echo $line | awk '{print "UUID=" $1, $2, $3, " defaults 0 0"}')
        echo "$modified_line" >> ${sysInfoPath}/tmp_fstab
    else
# LVM 类型，修改设备名称并加上 /dev/mapper/
        if [ "$(echo $line | awk '{print NF}')" -eq 3 ]; then
            modified_line=$(echo $line | awk -v name=$name '{print "/dev/mapper/" name, $2, $3, " defaults 0 0"}')
            echo "$modified_line" >> ${sysInfoPath}/tmp_fstab
        fi
    fi
done


cat /proc/mounts > ${sysInfoPath}/mounts
if [ $? == 0 ]; then
    LOG "INFO" "Save mounted information to file mounted_info"
else
    LOG "ERROR" "Failed to obtain the mounted information"
    exit 1;
fi

# LVM卷备份
mkdir -p ${sysInfoPath}/lvm_info

pvs --noheadings -o pv_name,vg_name,pv_uuid > ${sysInfoPath}/lvm_info/pvlist
LOG "INFO" "Save physical volumes to file pvlist success"
vgs --noheadings -o vg_name | awk '{print $1}' > ${sysInfoPath}/lvm_info/vglist
LOG "INFO" "Save volume groups to file vglist success"
vgs --noheadings -o vg_name | awk '{print $1}' | xargs -i vgcfgbackup -f ${sysInfoPath}/lvm_info/{} {}
if [ $? == 0 ]; then
    LOG "INFO" "The LVM information has been saved to a file named lvm_info"
else
    LOG "ERROR" "Failed to obtain the LVM information"
    exit 1;
fi

# 获取sysPathList所在的系统卷路径，这些可能在part卷，也可能在LVM卷
sysPathList=("/" "/usr" "/usr/local" "/var" "/boot" "/etc")
if [ -e "/opt" ]; then # /opt 不一定存在
    sysPathList=("${sysPathList[@]}" "/opt")
fi
df -hT ${sysPathList[*]} | sed -n '2,$p' | awk '{print $1}' | sort -u > ${sysInfoPath}/sysvol
if [ $? == 0 ]; then
    LOG "INFO" "Get disk info successfully, saved to file sysvol"
else
    LOG "ERROR" "Failed to execute df -hT command"
    exit 1;
fi

# 获取ip&route信息
ip -o addr show | awk '{printf "name=%s %s=%s brd=%s\n", $2,$3,$4,$6}' | egrep -v "lo" > ${sysInfoPath}/network
ip route show > ${sysInfoPath}/route
LOG "INFO" "Save ip and route info to file network & route"

# CPU platform
uname -m > ${sysInfoPath}/cpu_arch

function checkpath()
{
    local filePath=$1
    local realPath=$(realpath "${filePath}")
    if [ $? -ne 0 ]; then
        LOG "ERROR" "${filePath} is not a valid path"
        exit 1
    fi

    if [ ! -d "${realPath}" ]; then
        LOG "ERROR" "Directory does not exist: ${realPath}"
        exit 1
    fi

    local expectedPath=$(realpath "${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/slog/Plugins/FilePlugin/sys_info")

    echo "${realPath}" | grep -q "^${expectedPath}"
    if [ $? -ne 0 ]; then
        LOG "ERROR" "Refused: ${realPath} is not under expected path ${expectedPath}"
        exit 1
    fi
}

\cp -r $sysInfoPath/* $mntSysInfoPath
if [ $? == 0 ]; then
    checkpath "$sysInfoPath"
    rm -rf "$sysInfoPath"
    LOG "INFO" "Delete mntSysInfoPath successfully"
else
    LOG "ERROR" "Failed to execute copy command, from $sysInfoPath to $mntSysInfoPath"
    exit 1;
fi