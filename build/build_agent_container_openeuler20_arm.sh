#!/usr/bin
########################################
#  This file is part of the open-eBackup project.
# Copyright (c) 2024 Huawei Technologies Co.,Ltd.
#
# open-eBackup is licensed under MPL v2.
# You can use this software according to the terms and conditions of the MPL v2.
# You may obtain a copy of MPL v2 at:
#
#          https://www.mozilla.org/en-US/MPL/2.0
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
# See the MPL v2 for more details.
########################################

set -x

BIN_PATH=$1
CUR_PATH=$(cd $(dirname $0);pwd)
if [ -z "$BIN_PATH" ];then
    BIN_PATH=${CUR_PATH}/../../open-eBackup-bin
fi
echo $BIN_PATH

cp -rf ${CUR_PATH}/../src/Infrastructure_OM/ci/script/agent_build_script/* $BIN_PATH/agent_build_bin || exit 1
cp -rf ${BIN_PATH}/agent_build_bin/common $BIN_PATH/agent_build_bin/openeuler20-aarch64/systemtools || exit 1
cp -rf ${CUR_PATH}/../src/Infrastructure_OM/ci/build/compile/Dockerfile.* $BIN_PATH/agent_build_bin || exit 1

cd ${BIN_PATH}/agent_build_bin
docker build . -f Dockerfile.openeuler20-aarch64 --network host -t open-ebackup-agent:openeuler-20-arm
