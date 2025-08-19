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

# check install files
ls CMake-3.28.2.tar.gz
# clear
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}

tmp_cpus=$(grep -w processor /proc/cpuinfo|wc -l)

tar xzf CMake-3.28.2.tar.gz
pushd CMake-3.28.2
./configure --prefix=${install_dir}
make -j ${tmp_cpus}
make install
popd
rm -rf CMake-3.28.2

#link
[ -e "/usr/local/bin/cmake" ] && rm -rf /usr/local/bin/cmake
ln -sf ${install_dir}/bin/* /usr/local/bin

echo "Successfully installed the tool cmake 3.28.2 ."
