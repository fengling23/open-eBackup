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
export binary_path="${code_path}/../open-source-obligation" # 开源二进制文件存放路径
export build_type="release"

module="all"

# Get parameters
while getopts "p:m:" opt
do
    case $opt in
      m)
        module="$OPTARG"
        ;;
      p)
        binary_path="$OPTARG"
        ;;
      *)
        echo "Invalid option."
        help
        exit 1
        ;;
    esac
done

# Pack agent
function Pack_agent() {
    echo "Start to pack Agent."
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_pkg_opensource.sh || exit 1
    echo "Pack Agent success."
}

# Pack file
function build_file() {
    echo "Start to pack FilePlugin..."
    sh ${code_path}/src/AppPlugins/file/CI/script/pack_opensource.sh || exit 1
    echo "Pack FilePlugin success."
}

# Pack nas
function pack_nas() {
    echo "Start to pack nasPlugin..."
    sh ${code_path}/src/AppPlugins/nas/CI/script/pack_opensource.sh || exit 1
    echo "Pack nasPlugin success."
}

# Pack object
function pack_object() {
    echo "Start to pack FilePlugin..."
    sh ${code_path}/src/AppPlugins/obs/CI/script/pack_opensource.sh || exit 1
    echo "Pack FilePlugin success."
}

# Pack genaradb
function Pack_database() {
    echo "Start to pack GeneralDBPlugin..."
    sh ${code_path}/src/AppPlugins/database/CI/script/pack_opensource.sh || exit 1
    echo "Pack GeneralDBPlugin success."
}

# Pack virtulization
function pack_virtulization() {
    echo "Start to pack VirtualizationPlugin..."
    sh ${code_path}/src/AppPlugins/virtualization/CI/scripts/pack_opensource.sh || exit 1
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
    "virtulization")
        pack_virtualization
        ;;
    *)
        pack_agent
        pack_file
        pack_nas
        pack_object
        pack_database
        pack_virtualization
        ;;
esac

