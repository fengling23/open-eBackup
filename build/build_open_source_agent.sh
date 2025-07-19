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

# env params
export workspace=${1:-"/usr1/"} # 工作目录
export code_path=${2:-"${WORKSPACE}/REST_API"}  # 开源代码存放路径
export binary_path=${3:-"${WORKSPACE}/open-source-obligation"} # 开源二进制文件存放路径
export build_type="release"

if [ $4 == "agent" ];then
    # build agent
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_opensource.sh || exit 1
    echo "Build Agent success."

elif [ $4 == "file" ];then
    # build file
    sh ${code_path}/src/AppPlugins/file/CI/script/build_opensource.sh || exit 1
    echo "Build FilePlugin success."

elif [ $4 == "database"  ];then
    # build genaradb
    sh ${code_path}/src/AppPlugins/database/CI/script/build_opensource.sh || exit 1
    echo "Build GeneralDBPlugin success."

elif [ $4 == "virtulization"  ];then
    # build virtulization
    sh ${code_path}/src/AppPlugins/virtualization/CI/scripts/build_opensource.sh || exit 1
    echo "Build VirtualizationPlugin success."

else
    # build agent
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_opensource.sh || exit 1
    echo "Build Agent success."

    # build file
    sh ${code_path}/src/AppPlugins/file/CI/script/build_opensource.sh || exit 1
    echo "Build FilePlugin success."

    # build genaradb
    sh ${code_path}/src/AppPlugins/database/CI/script/build_opensource.sh || exit 1
    echo "Build GeneralDBPlugin success."

    # build virtulization
    sh ${code_path}/src/AppPlugins/virtualization/CI/scripts/build_opensource.sh || exit 1
    echo "Build VirtualizationPlugin success."
fi
