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

if [ -z "$(uname -a | grep aarch64)" ];then
    cp x86/apache-maven-3.8.8-bin.tar.gz .    
else
    cp arch/apache-maven-3.8.8-bin.tar.gz .    
fi

# clear
[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}
tar xzf apache-maven-3.8.8-bin.tar.gz
cp -fr apache-maven-3.8.8/* ${install_dir}

#set env
sed -i '/M2_HOME/d' /etc/profile
echo "export M2_HOME=${install_dir}" >> /etc/profile
echo 'export PATH=$M2_HOME/bin:$PATH' >> /etc/profile

chmod -R 755 ${install_dir}

#set link
ln -sf ${install_dir}/bin/mvn /usr/local/bin/mvn
ln -sf ${install_dir}/bin/mvnDebug /usr/local/bin/mvnDebug
ln -sf ${install_dir}/bin/mvnyjp /usr/local/bin/mvnyjp
