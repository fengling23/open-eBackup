#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2023. All rights reserved.
# script for install openEuler:make 4.3-4.oe2203sp3
# version: 4.3-4.oe2203sp3
# change log:
# ***********************************************************************
set -eux
set -o pipefail

install_dir=$1

# check install files
ls make-4.3-4.oe2203sp3.src.rpm

# clear
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}

# install
cp make-4.3-4.oe2203sp3.src.rpm ${install_dir}
cd ${install_dir}
rpm -ivh make-4.3-4.oe2203sp3.src.rpm

cd /root/rpmbuild/SOURCES/
tar -zxvf make-4.3.tar.gz
cd make-4.3
#打补丁
patch --no-backup-if-mismatch  -p1 --fuzz=0 <../make-4.3-j8k.patch
patch --no-backup-if-mismatch  -p1 --fuzz=0 <../make-4.3-weird-shell.patch

#开始编译
tmp_cpus=$(grep -w processor /proc/cpuinfo|wc -l)
./configure --prefix=${install_dir}
make -j ${tmp_cpus}
make install

#link
ln -sf ${install_dir}/bin/make ${install_dir}/bin/gmake
ln -sf ${install_dir}/bin/* /usr/local/bin

echo "Successfully installed the tool make 4.3"