#!/bin/sh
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
set -ex

CUR_PATH=$(cd $(dirname $0);pwd)

# env params
export code_path="${CUR_PATH}/.."  # 开源代码存放路径
export binary_path="${code_path}/../open-eBackup-bin" # 开源二进制文件存放路径
export build_type="release"
share_path=""
module="all"
NO_NEED_MOUNT=0

echo "Version=${Version}"
if [ "${Version}" = "" ]; then
    echo "No version set"
    exit 1
fi

echo "MS_IMAGE_TAG=${MS_IMAGE_TAG}"
if [ "${MS_IMAGE_TAG}" = "" ]; then
    echo "No MS_IMAGE_TAG set"
    exit 1
fi

# Get parameters
while getopts "p:m:i:" opt
do
    case $opt in
      m)
        module="$OPTARG"
        ;;
      p)
        binary_path="$OPTARG"
        ;;
      i)
        share_path="$OPTARG"
        NO_NEED_MOUNT=1
        ;;
      *)
        echo "Invalid option."
        help
        exit 1
        ;;
    esac
done

export "binary_path=$(cd $binary_path;pwd)"

if [ "$share_path" != "" ]; then
    if [ "$(mount | grep $share_path | grep $binary_path)" == "" ]; then
        if [ "$(uname -a |grep 'Linux')" != "" ]; then
            mount -t nfs $share_path $binary_path
        elif [ $(uname -a | grep "AIX") != "" ];then
            mount -o rw,bg,hard,nointr,rsize=262144,wsize=262144,timeo=600 $share_path $binary_path
        else
           "Not support the OS [`uname -a`]."
           exit 1
        fi
    fi
fi

# Pack agent
function pack_agent() {
    echo "Start to pack Agent."
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/pack_final_agent.sh || exit 1
    echo "Pack Agent success."
}

# Pack file
function pack_file() {
    echo "Start to pack FilePlugin..."
    sh ${code_path}/src/AppPlugins/file/CI/script/pack_opensource.sh || exit 1
    cp -rf ${code_path}/src/framework/output_pkg/FilePlugin*.tar.xz  ${binary_path}/Plugins/Linux/
    echo "Pack FilePlugin success."
}

# Pack nas
function pack_nas() {
    echo "Start to pack nasPlugin..."
    sh ${code_path}/src/AppPlugins/nas/CI/script/pack_opensource.sh || exit 1
    cp -rf ${code_path}/src/framework/output_pkg/NasPlugin*.tar.xz  ${binary_path}/Plugins/Linux/
    echo "Pack nasPlugin success."
}

# Pack object
function pack_object() {
    echo "Start to pack FilePlugin..."
    sh ${code_path}/src/AppPlugins/obs/CI/script/pack_opensource.sh || exit 1
    echo "Pack FilePlugin success."
}

# Pack genaradb
function pack_database() {
    echo "Start to pack GeneralDBPlugin..."
    sh ${code_path}/src/AppPlugins/database/CI/script/pack_opensource.sh || exit 1
    cp -rf ${code_path}/src/framework/output_pkg/GeneralDBPlugin*.tar.xz  ${binary_path}/Plugins/Linux/
    echo "Pack GeneralDBPlugin success."
}

# Pack virtualization
function pack_virtualization() {
    echo "Start to pack VirtualizationPlugin..."
    sh ${code_path}/src/AppPlugins/virtualization/CI/script/pack_opensource.sh || exit 1
    cp -rf ${code_path}/src/framework/output_pkg/Virtualization*.tar.xz  ${binary_path}/Plugins/Linux/
    echo "Pack VirtualizationPlugin success."
}

# Help
function help() {
    echo "sh build_open_source_agent.sh  -m <module> -p <binary path>"
    echo "  -m: The module will be compiled."
    echo "  -p: The binary package path of open-eBackup."
}



case $module in
    "agent")
        pack_agent
        ;;
    "file")
        pack_file
        ;;
    "nas")
        pack_nas
        ;;
    "object")
        pack_object
        ;;
    "database")
        pack_database
        ;;
    "virtualization")
        pack_virtualization
        ;;
    *)
        pack_file
        pack_nas
        # pack_object
        pack_database
        pack_virtualization
        pack_agent
        ;;
esac

