#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2019. All rights reserved.
# script for install ccache
# version: 1.0.0
# change log:
# ***********************************************************************

set -eux
set -o pipefail

install_dir=$1

ls ccache-4.6.1.tar.gz
[ -d "${install_dir}" ] && rm -rf ${install_dir}

tmp_cpus=$(grep -w processor /proc/cpuinfo | wc -l)

# check install files
cp ccache-4.6.1.tar.gz /opt/buildtools

#cp zstd-1.5.0-2.oe2203sp1.src.rpm /opt/buildtools
#pushd /opt/buildtools
#rpm2cpio zstd-1.5.0-2.oe2203sp1.src.rpm | cpio -di
#tar -zxf zstd-1.5.0.tar.gz
#cd zstd-1.5.0
#make -j ${tmp_cpus}
#make install
#cp /opt/buildtools/zstd-1.5.0/lib/libzstd.so.1.5.0 /usr/lib64/
#ln -sf  /usr/lib64/libzstd.so.1.5.0 /usr/lib64/libzstd.so.1

cd /opt/buildtools
tar -zxf ccache-4.6.1.tar.gz
cd ccache-4.6.1
mkdir -p build && cd build
cmake .. -DREDIS_STORAGE_BACKEND=OFF
make -j ${tmp_cpus}
make install

