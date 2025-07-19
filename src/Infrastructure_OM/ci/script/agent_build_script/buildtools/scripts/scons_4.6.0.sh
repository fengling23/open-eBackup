#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2023. All rights reserved.
# script for install SCons-4.6.0
# version: 4.6.0
# change log:
# ***********************************************************************
set -eux
set -o pipefail

install_dir=$1
# check install files
# check denpendence
which python
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}

ls SCons-4.6.0-py3-none-any.whl

# install
pip3 install SCons-4.6.0-py3-none-any.whl

# Environment Variable
sed -i '/SCONS_HOME/d' /etc/profile
echo "export SCONS_HOME=${install_dir}" >> /etc/profile
echo 'export PATH=${SCONS_HOME}/bin:$PATH' >> /etc/profile