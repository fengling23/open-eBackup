#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2022. All rights reserved.
# script for install artget-1.5.2
# version: 1.0.0
# change log:
# ***********************************************************************
set -eux
set -o pipefail
install_dir=$1
#check install files
ls artget
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}

# install
cp -f artget ${install_dir}
# chmod
chmod -R 755 ${install_dir}

# set env
sed -i '/ARTGET_HOME/d' /etc/profile
sed -i '/artget_home/d' /etc/profile
echo "export artget_home=${install_dir}" >> /etc/profile
echo "export ARTGET_HOME=${install_dir}" >> /etc/profile
echo 'export PATH=$ARTGET_HOME:$PATH' >> /etc/profile