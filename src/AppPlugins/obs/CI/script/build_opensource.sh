#!/bin/sh
#
# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at
# http://mozilla.org/MPL/2.0/.
#
# Copyright (c) [2024] Huawei Technologies Co.,Ltd.
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
#
OBS_ROOT_DIR=$(cd $(dirname $0)/../..; pwd)
FRAMEWORK_DIR=$(cd "${OBS_ROOT_DIR}/../../framework"; pwd)
MODULE_PATH=$(cd "${OBS_ROOT_DIR}/../../Module"; pwd)
COMMON_PATH=${FRAMEWORK_DIR}/build/common
BACKUP_PATH=$(cd "${OBS_ROOT_DIR}/../../FS_Backup"; pwd)
. ${COMMON_PATH}/common.sh
SCRIPT_NAME=$(basename $0)
OBLIGATION_ROOT=${binary_path}
if [ -z "$OBLIGATION_ROOT" ]; then
    log_echo "ERROR" "Please export binary_path={open-source-obligation path}"
    exit 1
fi
build_type=$1
if [ -z "${build_type}" ];then
    build_type="Debug"
fi

main()
{
    # build framework
    sh ${FRAMEWORK_DIR}/build/build.sh
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building plugin framework failed"
        exit 1
    fi

    # build Module
    sh ${MODULE_PATH}/build/build_module.sh "-type=${build_type}" -NAS=ON
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building Module failed"
        exit 1
    fi

    # build backup
    sh ${OBS_ROOT_DIR}/build/build_backup.sh "-type=${build_type}"
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building backup module failed"
        exit 1
    fi

    # build scanner
    sh ${OBS_ROOT_DIR}/build/build_scanner.sh ${OBLIGATION_ROOT}
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building plugin scanner failed"
        exit 1
    fi

    # build obs plugin
    sh ${OBS_ROOT_DIR}/build/build_obs.sh "${build_type}"
    if [ $? -ne 0 ]; then
        log_echo "ERROR" "Building file lib failed"
        exit 1
    fi
    exit 0

    # pack nas plugin
    echo "==========pack obs plugin=========="
    sh ${OBS_ROOT_DIR}/CI/script/pack.sh "${build_type}"
    exit 0
}

main