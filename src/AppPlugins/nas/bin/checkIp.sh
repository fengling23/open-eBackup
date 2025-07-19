#!/bin/bash
LOG_FILE=${DATA_BACKUP_AGENT_HOME}/DataBackup/ProtectClient/ProtectClient-E/slog/Plugins/NasPlugin/dme_nas.log

function log_echo()
{
    local logType="$1"
    local message="$2"
    echo "[$(date "+%Y-%m-%d %H:%M:%S")][${logType}][ ${message} ][$(whoami)]" >>${LOG_FILE}
}

IpCheck()
{
    ip_string="$1"
    log_echo "INFO" "ipAddrs is :${ip_string}"
    if [[ -z $1 ]];then
        log_echo "ERROR" "ip messages  is empty, please check it."
        return 1
    fi
    ips="${ip_string//','/ }"
    log_echo "INFO" "ips is :$ips."
    for i_ip in $ips;
    do
        curl -kv --connect-timeout 0.1 -m 2 ${i_ip}:8088 2>&1 | grep ${i_ip} | grep -q Connected
        if [ $? -eq 0 ];then
            log_echo "INFO" "${i_ip} is ok."
            return 0
        fi
        log_echo "ERROR" "can't access ip: ${i_ip}."
    done
    log_echo "ERROR" "all ips can't access, please check it."
    return 1
}

function main()
{
    IpCheck "$@"
}

main "$@"