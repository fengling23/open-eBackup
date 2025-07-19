#!/bin/bash
OBS_ROOT_DIR=$(cd "$(dirname ${BASH_SOURCE[0]})/../.."; pwd)
FRAMEWORK_DIR=$(cd "${OBS_ROOT_DIR}/../../framework"; pwd)
SCANNER_DIR=$(cd "${OBS_ROOT_DIR}/../../FS_Scanner"; pwd)
BACKUP_DIR=$(cd "${OBS_ROOT_DIR}/../../FS_Backup"; pwd)
MODULE_DIR=$(cd "${OBS_ROOT_DIR}/../../Module"; pwd)
source ${FRAMEWORK_DIR}/build/common/common.sh
SCRIPT_NAME="${BASH_SOURCE[0]##*/}"
function main()
{
    # build framework
    sh ${OBS_ROOT_DIR}/build/build_framework.sh $@
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building plugin framework failed"
        exit 1
    fi

    export MODULE_ROOT_PATH=${MODULE_DIR}
    sh ${BACKUP_DIR}/build/src/make_backup.sh --path=${MODULE_DIR} --mode=OBS
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building backup failed"
        exit 1
    fi

    sh ${SCANNER_DIR}/build/make_scanner_for_plugin.sh --path=${MODULE_DIR} --mode=OBS
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building scanner failed"
        exit 1
    fi

    # build obs plugin
    sh ${OBS_ROOT_DIR}/build/build_obs.sh "$@"
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building obs lib failed"
        exit 1
    fi
    exit 0
}

main "$@"