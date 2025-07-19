#!/bin/bash
# build plugin framework
OBS_ROOT_PATH=$(cd "$(dirname ${BASH_SOURCE[0]})/.."; pwd)
BACKUP_DIR=$(cd "${OBS_ROOT_PATH}/../../FS_Backup"; pwd)
MODULE_DIR=$(cd "${OBS_ROOT_PATH}/../../Module"; pwd)
build_type=$1
function build_scanner()
{
    export MODULE_ROOT_PATH=${MODULE_DIR}
    sh ${BACKUP_DIR}/build/src/make_backup.sh --path=${MODULE_DIR} --mode=OBS
    exit $?
}

build_scanner
exit $?