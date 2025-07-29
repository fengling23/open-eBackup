#!/bin/bash
umask 077 # 删除
## 该脚本目的是对第三方设备做挂载，检查NasShared是否有效
## 需要输入挂载路径和挂载的源ip

SCRIPT_PATH=$(dirname $0)
SCRIPT_NAME="${0##*/}"
NAS_NAME="NasPlugin"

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

KRB5PREFIX="${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/tmp/krb5_"
TGTPREFIX="${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/tmp/tkt_"
LOG_FILE=${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/slog/Plugins/${NAS_NAME}/dme_nas.log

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

function krb5_kinit_TGTticket_by_keytab()
{
    local user="$1"
    local keytab_path=`realpath $2`
    local config_path=`realpath $3`
    # krb5 credentials cache file path
    local cc_path=`realpath $4`
    if [[ "$keytab_path" != "${KRB5PREFIX}"* ]];then
        LOG "ERR" "krb5 keytab path: $keytab_path is invailed"
        return -1;
    fi
    if [[ "$config_path" != "${KRB5PREFIX}"* ]];then
        LOG "ERR" "krb5 config path: $config_path is invailed"
        return -1;
    fi
    if [[ "$cc_path" != "${TGTPREFIX}"* ]];then
        LOG "ERR" "krb5 cache path: $cc_path is invailed"
        return -1;
    fi
    local envKRB5CCNAME = "FILE:${cc_path}"
    local ret=-2
    local retry=0
    while [[ $ret -ne 0 && retry -lt 5 ]]
    do
        ++retry
        KRB5_CONFIG=${config_path} KRB5CCNAME=${envKRB5CCNAME} kinit ${user} -kt ${keytab_path}
        ret=$?
        if [ $ret -ne 0 ];then
            LOG "ERROR" "Failed to kinit user: ${user} using keytab file: ${keytab_path}, ret: $ret, retry: $retry"
            sleep 1s
        fi
    done
    if [ $ret -ne 0 ];then
        LOG "ERROR" "Failed to kinit user: ${user} using keytab file: ${keytab_path} after all retry"
        return $ret
    fi
    LOG "INFO" "kinit user: ${user} using keytab file: ${keytab_path} success."
    return $ret
}

function krb5_kinit_TGTticket_by_password()
{
    local user="$1"
    local password=$(echo "$2" | base64 -d)
    local config_path="$3"
    # krb5 credentials cache file path
    local cc_path=`realpath $4`
    if [[ "$config_path" != "${KRB5PREFIX}"* ]];then
        LOG "ERR" "krb5 config path: $config_path is invailed"
        return -1;
    fi
    if [[ "$cc_path" != "${TGTPREFIX}"* ]];then
        LOG "ERR" "krb5 cache path: $cc_path is invailed"
        return -1;
    fi
    local envKRB5CCNAME="FILE:${cc_path}"
    local ret=-2
    local retry=0
    while [[ $ret -ne 0 && retry -lt 5 ]]
    do
        ++retry
        echo ${password} | KRB5_CONFIG=${config_path} KRB5CCNAME=${envKRB5CCNAME} kinit ${user}
        ret=$?
        if [ $ret -ne 0 ];then
            LOG "ERROR" "Failed to kinit user: ${user} using password"
            sleep 1s
        fi
    done
    password=""
    if [ $ret -ne 0 ];then
        LOG "ERROR" "Failed to kinit user: ${user} using password after all retry"
        return $ret
    fi
    LOG "INFO" "kinit user: ${user} using password success."
    return $ret
}

function main()
{
    local retCode=0
    local L_OPERATION=$1
    case "${L_OPERATION}" in
    ktb)
        krb5_kinit_TGTticket_by_keytab "$2" "$3" "$4" "$5"
        retCode=$?
        return ${retCode}
        ;;
    psd)
	    read -s -t 15 -r passwdInfo
        krb5_kinit_TGTticket_by_password "$2" "$passwdInfo" "$3" "$4"
        retCode=$?
        passwdInfo=""
        return ${retCode}
        ;;
    *)
        LOG "ERROR" "Invalid operation."
        return 1
        ;;
    esac

    return 0
}
main "$@"