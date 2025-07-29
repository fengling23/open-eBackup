#!/bin/bash
FILE_ROOT_DIR=$(cd "$(dirname ${BASH_SOURCE[0]})/../.."; pwd)
FRAMEWORK_DIR=$(cd "${FILE_ROOT_DIR}/../../framework"; pwd)
source ${FRAMEWORK_DIR}/build/common/common.sh
SCRIPT_NAME="${BASH_SOURCE[0]##*/}"
build_type=$1
function main()
{
    # build framework
    sh ${FILE_ROOT_DIR}/build/build_framework.sh "${build_type}"
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building plugin framework failed"
        exit 1
    fi

    # build Scanner
    sh ${FILE_ROOT_DIR}/build/build_scanner.sh "${build_type}"
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building plugin scanner failed"
        exit 1
    fi

    # build backup
    sh ${FILE_ROOT_DIR}/build/build_backup.sh "${build_type}"
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building backup module failed"
        exit 1
    fi

    # build file plugin
    sh ${FILE_ROOT_DIR}/build/build_nas.sh "${build_type}"
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building file lib failed"
        exit 1
    fi
    exit 0
}

main