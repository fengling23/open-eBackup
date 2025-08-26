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

# clear
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}

if [ ! -z "$(uname -a|grep aarch64)" ];then
    unzip arch/gradle-8.4.0-bin.zip -d ${install_dir}/

    #set env
    sed -i '/GRADLE_HOME/d' /etc/profile
    echo "export GRADLE_HOME=${install_dir}/gradle-8.4" >> /etc/profile
    echo 'export PATH=$GRADLE_HOME/bin:$PATH' >> /etc/profile

    #create link
    ln -sf ${install_dir}/gradle-8.4/bin/* /usr/local/bin
fi
