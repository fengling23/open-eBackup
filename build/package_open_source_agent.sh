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

if [ "$4" == "agent" ];then
    # build agent
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_pkg_opensource.sh || exit 1
    echo "Pack Agent success."

elif [ "$4" == "file" ];then
    # build file
    sh ${code_path}/src/AppPlugins/file/CI/script/pack_opensource.sh || exit 1
    echo "Pack FilePlugin success."

elif [ "$4" == "database"  ];then
    # build genaradb
    sh ${code_path}/src/AppPlugins/database/CI/script/pack_opensource.sh || exit 1
    echo "Pack GeneralDBPlugin success."

elif [ "$4" == "virtulization"  ];then
    # build virtulization
    sh ${code_path}/src/AppPlugins/virtualization/CI/scripts/pack_opensource.sh || exit 1
    echo "Pack VirtualizationPlugin success."

else
    # Pack file
    sh ${code_path}/src/AppPlugins/file/CI/script/pack_opensource.sh || exit 1
    echo "Pack FilePlugin success."

    # Pack genaradb
    sh ${code_path}/src/AppPlugins/database/CI/script/pack_opensource.sh || exit 1
    echo "Pack GeneralDBPlugin success."

    # Pack virtulization
    sh ${code_path}/src/AppPlugins/virtualization/CI/scripts/pack_opensource.sh || exit 1
    echo "Pack VirtualizationPlugin success."

    # Pack agent
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_pkg_opensource.sh || exit 1
    echo "Pack Agent success."
fi
