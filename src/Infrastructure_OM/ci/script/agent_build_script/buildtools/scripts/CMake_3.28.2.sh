#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2023. All rights reserved.
# script for install cmake-3.28.2
# version: 1.0.0
# change log:
# ***********************************************************************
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