#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2023. All rights reserved.
# script for install gradle 8.4.0
# version: 8.4.0
# change log:
# ***********************************************************************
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
