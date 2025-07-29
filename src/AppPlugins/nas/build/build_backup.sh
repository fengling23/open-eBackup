#!/bin/bash
# build plugin framework
FILE_ROOT_DIR=$(cd "$(dirname ${BASH_SOURCE[0]})/.."; pwd)
BACKUP_DIR=$(cd "${FILE_ROOT_DIR}/../../FS_Backup"; pwd)
MODULE_DIR=$(cd "${FILE_ROOT_DIR}/../../Module"; pwd)
build_type=$1
function build_scanner()
{
    export MODULE_ROOT_PATH=${MODULE_DIR}
    sh ${BACKUP_DIR}/build/src/make_backup.sh --path=${MODULE_DIR} --mode=NAS
    exit $?
}

build_scanner
exit $?