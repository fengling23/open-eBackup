#!/bin/bash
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

set -eux
set -o pipefail

install_dir=$1

ls ccache-4.6.1.tar.gz
[ -d "${install_dir}" ] && rm -rf ${install_dir}

tmp_cpus=$(grep -w processor /proc/cpuinfo | wc -l)

# check install files
cp ccache-4.6.1.tar.gz /opt/buildtools

cd /opt/buildtools
tar -zxf ccache-4.6.1.tar.gz
cd ccache-4.6.1
mkdir -p build && cd build
cmake .. -DREDIS_STORAGE_BACKEND=OFF
make -j ${tmp_cpus}
make install

