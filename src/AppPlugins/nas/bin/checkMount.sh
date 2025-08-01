#!/bin/bash
umask 077
## 该脚本目的是对第三方设备做挂载，检查NasShared是否有效
## 需要输入挂载路径和挂载的源ip

SCRIPT_PATH=$(dirname $0)
SCRIPT_NAME="${0##*/}"
NAS_NAME="NasPlugin"
LOG_FILE=${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/slog/Plugins/${NAS_NAME}/dme_nas.log
IP_RULE='^(2[0-4][0-9]|25[0-5]|1[0-9][0-9]|[1-9]?[0-9])(\.(2[0-4][0-9]|25[0-5]|1[0-9][0-9]|[1-9]?[0-9])){3}$'
DOMAIN_RULE='^[a-zA-Z0-9][-a-zA-Z0-9]\{0,\}\(\.[a-zA-Z0-9][-a-zA-Z0-9]\{0,\}\)\+$'
IPV6_RULE='(([0-9A-Fa-f]{1,4}:){7}([0-9A-Fa-f]{1,4}{1}|:))|(([0-9A-Fa-f]{1,4}:){6}(:[0-9A-Fa-f]{1,4}{1}|((22[0-3]|2[0-1][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})([.](25[0-5]|2[0-4][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})){3})|:))|(([0-9A-Fa-f]{1,4}:){5}(:[0-9A-Fa-f]{1,4}{1,2}|:((22[0-3]丨2[0-1][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})([.](25[0-5]|2[0-4][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})){3})|:))|(([0-9A-Fa-f]{1,4}:){4}(:[0-9A-Fa-f]{1,4}{1,3}|:((22[0-3]丨2[0-1][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})([.](25[0-5]|2[0-4][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})){3})|:))|(([0-9A-Fa-f]{1,4}:){3}(:[0-9A-Fa-f]{1,4}{1,4}|:((22[0-3]丨2[0-1][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})([.](25[0-5]|2[0-4][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})){3})|:))|(([0-9A-Fa-f]{1,4}:){2}(:[0-9A-Fa-f]{1,4}{1,5}|:((22[0-3]丨2[0-1][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})([.](25[0-5]|2[0-4][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})){3})|:))|(([0-9A-Fa-f]{1,4}:){1}(:[0-9A-Fa-f]{1,4}{1,6}|:((22[0-3]丨2[0-1][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})([.](25[0-5]|2[0-4][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})){3})|:))|(:(:[0-9A-Fa-f]{1,4}{1,7}|:((22[0-3]丨2[0-1][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})([.](25[0-5]|2[0-4][0-9]|[0-1][0-9][0-9]|0[1 -9][0-9]|([0-9])]{1,2})){3})|:))'
MOUNT_PATH_LEN=512
ROOT_USER="root" # Nas插件check只能以root用户运行

#定义一些变量

function LOG()
{
    if [ ! -z "$LOG_FILE" ]
    then
        local dirName=$(dirname "$LOG_FILE")
        mkdir -p $dirName

        local newLogFile=0
        if [ -f "$LOG_FILE" ]
        then
            local logSize=$(stat -c "%s" "$LOG_FILE")
            if [ $logSize -gt 10485760 ]
            then
                mv ${LOG_FILE} ${LOG_FILE}.old
                newLogFile=1
            fi
        fi

        if [ $newLogFile == "1" ]
        then
            touch $LOG_FILE
        fi
    fi

    local log_level=$1
    local log_content=$2
    local log_time=$(date +"%Y-%m-%d %H:%M:%S")
    echo -e "[${log_time}][${log_level}][ ${log_content} ][$$][${SCRIPT_NAME}][$(whoami)]" | tee -a "$LOG_FILE"
    return 0
}

function third_nfs_device_mount()
{
    local mount_ip="$1"
    local mount_path="$(echo "$2" | base64 -d)"
    local local_path="$3"
    local proto_version="$4"
    local options="$5"
    local mount_options="nolock"
    local ret=0

    if [ "${options}" != "" ];then
        mount_options="${mount_options},${options}"   # add other options as required by user.
    fi

    if [[ "${proto_version}" != "" ]];then
        mount_options="${mount_options},vers=${proto_version}"  # add version except 3 if user pass it.
    fi

    umount -f ${local_path} 2>&1
    mkdir -p ${local_path}
    local retry_cnt=0
    until [ "$retry_cnt" -ge 2 ]
    do
        mount -t nfs  -o noexec -o nosuid -o ${mount_options} ${mount_ip}:"${mount_path}" ${local_path} >> $LOG_FILE 2>&1
        ret=$?
        if [ $ret -eq 0 ]; then
            LOG "INFO" "mount -t nfs  -o noexec -o nosuid -o ${mount_options} ${mount_ip}:${mount_path} ${local_path} success."
            break
        fi
        retry_cnt=$((retry_cnt+1))
        sleep 1
        LOG "INFO" "retrying ${retry_cnt} ..."
    done

    if [ $ret -ne 0 ];then
        LOG "ERROR" "mount -t nfs  -o noexec -o nosuid -o ${mount_options} ${mount_ip}:${mount_path} ${local_path} failed."
    fi
    return $ret
}

function check_ip_connect()
{
    local mount_ip="$1"
    if [ -z "${mount_ip}" ];then
        LOG "ERROR" "Failed to get the input ip"
        return 1
    fi
    local ret=0
    ping "${mount_ip}" -w 1
    ret=$?
    if [ $ret -ne 0 ];then
        curl -kv "${mount_ip}:111" 2>&1 | grep -q Connected
        if [ $? -ne 0 ];then
            LOG "ERROR" "Failed to ping ${mount_ip}"
            return $ret
        fi
    fi
    return 0
}

function checkpath() 
{
	local filePath=$1
	local realPath=`realpath ${filePath}`
	if [ $? -ne 0 ];then
		LOG "ERROR" "${realPath} is not the effective path"
		exit 1
	fi
    if [ ! -d "${realPath}" ];then
		LOG "ERROR" "Filepath is not existed"
		exit 1
	fi
    echo "${realPath}" | grep -q "^/mnt"
    if [ $? -ne 0 ];then
        LOG "ERROR" "local path is not in the folder /mnt/."
        exit 1
    fi
}

function umount_volume() 
{
    if [ -z "$1" ]; then
        LOG "ERROR" "No Mount point specified"
        return 1
    fi

    local L_RESULT
    L_RESULT=$(umount -f $1 2>&1)
    if [ $? -ne 0 ]; then
        if [[ "${L_RESULT}" =~ "not mounted" ]]; then
            LOG "ERROR" "umount -f $1 failed, error: not mounted"
            return 0
        fi
        LOG "ERROR" "umount -f $1 failed, error: ${L_RESULT}"
        return 1
    fi
    checkpath "$1"
    LOG "INFO" "umount -f $1 success"
    if [ $(ls -1 $1 | wc -l) -eq 0 ];then
        rm -rf ${1}
    fi
    return 0
}

function mount_volume() 
{
    local mount_ip="$1"
    cd ${SCRIPT_PATH}

    local proto_type="$2"
    local proto_vers="$3"
    local mount_path="$4"
    local local_path="$5"
    local mount_options="$6"

    # 检查协议version信息
    if [ "X${proto_vers}" != X ];then
        echo "${proto_vers}" | grep -Eq "^[0-9\.]{1,5}$"
        if [ $? -ne 0 ];then
            LOG "ERROR" "version[${proto_vers}] cannot satisfy the requirement."
            exit 1
        fi
    fi

    # 检查IP/FQDN是否符合格式要求,否，则格式错误
	local ip_flag=0
	if [ $(echo ${mount_ip} | grep -Ec "${IP_RULE}") -gt 0 ] \
	    || [ $(echo ${mount_ip} | grep -c "${DOMAIN_RULE}") -gt 0 ] \
	    || [ $(echo ${mount_ip} | grep -Ec "${IPV6_RULE}") -gt 0 ]; then
	    ip_flag=1
	fi
	if [ ${ip_flag} -eq 0 ];then
	    LOG "ERROR" "IP[${mount_ip}] format is wrong, pls check"
        exit 1
	fi

    # 本地挂载路径要/mnt目录下的
    echo "${local_path}" | grep -q "^/mnt"
    if [ $? -ne 0 ];then
        LOG "ERROR" "local path isnot in the folder /mnt/."
        exit 1
    fi

    if [ $(echo "${mount_path}" |  wc -L) -gt ${MOUNT_PATH_LEN} ];then
        LOG "ERROR" "mount path length canot be more than ${MOUNT_PATH_LEN}."
        exit 1
    fi

    proto_type=$(echo "$proto_type" | tr 'A-Z' 'a-z')
    local ret=0
    if [ "X${proto_type}" == Xnfs ];then
        third_nfs_device_mount "${mount_ip}" "${mount_path}" "${local_path}" "${proto_vers}" "${mount_options}"
        ret=$?
    elif [ "X${proto_type}" == Xcifs  ];then
        LOG "INFO" "cifs not use this mount method"
        ret=$?
    else
        LOG "ERROR" "Wrong protocol Type"
        ret=1
    fi
    return "${ret}"
}

function main()
{
    if [ "$(whoami)" != "${ROOT_USER}" ];then
        echo "ERROR: The nas plugin script must be run by root user."
        exit 1
    fi
    local L_OPERATION=$1
    case "${L_OPERATION}" in
    mount)
        mount_volume "$2" "$3" "$4" "$5" "$6" "$7"
        return $?
        ;;
    umount)
        umount_volume "$2"
        return $?
        ;;
    *)
        LOG "ERROR" "Invalid operation."
        return 1
        ;;
    esac

    return 0
}
main "$@"