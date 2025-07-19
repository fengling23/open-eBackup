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

arch=x64
if [ ! -z "$(uname -a | grep aarch64)" ];then
    arch=aarch64
fi

# clear
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}

tar -xzf OpenJDK8U-jdk_${arch}_linux_hotspot_8u452b09.tar.gz
cp -fr jdk8u452-b09/*  ${install_dir}
# Environment Variable
sed -i '/JAVA_HOME/d' /etc/profile
sed -i '/JRE_HOME/d' /etc/profile
echo "export JAVA_HOME=${install_dir}" >> /etc/profile
echo "export JRE_HOME=${install_dir}/jre" >> /etc/profile
echo 'export CLASSPATH=.:$JAVA_HOME/lib/tools.jar' >> /etc/profile
echo 'export PATH=$JAVA_HOME/bin:$PATH' >> /etc/profile
echo 'export JAVA_HOME CLASSPATH PATH' >> /etc/profile

ln -fs ${install_dir}/bin/* /usr/local/bin

