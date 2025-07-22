#!/bin/bash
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
# build plugin framework
FILE_ROOT_DIR=$(cd $(dirname $0)/..; pwd)
SCANNER_DIR=${FILE_ROOT_DIR}/../../FS_Scanner
MODULE_DIR=${FILE_ROOT_DIR}/../../Module
OBLIGATION_ROOT=$1
if [ -z "$OBLIGATION_ROOT" ]; then
    echo "ERROR: Please provide open-source-obligation path"
    exit 1
fi
build_scanner()
{
    arch_type=$(uname -m)
    os_type=$(uname -s)

    if [ "$os_type" = "AIX" ]; then
        arch_type_dir="aix"
    elif [ "$arch_type" = "x86_64" ]; then
        arch_type_dir="x86_64_centos6"
    elif [ "$arch_type" = "aarch64" ]; then
        arch_type_dir="aarch64"
    else
        echo "ERR: Unsupported system architecture or OS"
        exit 1
    fi

    # 创建目标目录
    mkdir -p "${SCANNER_DIR}/lib"

    # 保存当前目录
    old_dir=$(pwd)

    # 进入目标目录，解压
    cd "${SCANNER_DIR}" || { echo "ERR: Cannot enter ${SCANNER_DIR}"; exit 1; }

    if [ "${os_type}" = "AIX" ]; then
         # AIX 使用 xzcat + tar 替代 -xJf
        xzcat "${OBLIGATION_ROOT}/FS_SCANNER/AIX/SCANNER_rel.tar.xz" | tar -xvf -
    else
        # 其他系统使用 .tar.gz
        tar -xzf "${OBLIGATION_ROOT}/FS_SCANNER/Linux/${arch_type_dir}/SCANNER_rel.tar.gz"
    fi
}

build_scanner
exit $?
