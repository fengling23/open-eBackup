#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2019. All rights reserved.
# script for install Apache Maven 3.8.8
# version: 1.0.0
# change log:
# ***********************************************************************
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
