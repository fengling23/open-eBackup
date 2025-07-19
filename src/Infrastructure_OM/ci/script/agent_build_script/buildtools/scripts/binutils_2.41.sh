#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2022. All rights reserved.
# script for install binutils-2.38
# version: 1.0.0
# change log:
# ***********************************************************************
set -eux
set -o pipefail

install_dir=$1

PKG_NAME="binutils-2.41"
if [ $OS_TYPE == "CentOS-6" ];then
    PKG_NAME="binutils-2.38"
fi

[ -z "${install_dir}" ] && install_dir=/opt/buildtools/$PKG_NAME
# check install files
ls  ${PKG_NAME}.tar.gz

# clear
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}

tmp_cpus=$(grep -w processor /proc/cpuinfo|wc -l)

# unzip packages
tar xvf ${PKG_NAME}.tar.gz
cd ${PKG_NAME}
mkdir -p build
cd build
# install
../configure --prefix=${install_dir} --enable-gold && make -j ${tmp_cpus} && make install-strip

ln -sf ${install_dir}/bin/* /usr/local/bin/
ln -sf ${install_dir}/bin/* /opt/buildtools/gcc-7.3.0/bin
ln -sf ${install_dir}/include/* /usr/local/include/
echo ${install_dir}/lib/ >> /etc/ld.so.conf
ldconfig

as --version
