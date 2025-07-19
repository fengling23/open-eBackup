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
