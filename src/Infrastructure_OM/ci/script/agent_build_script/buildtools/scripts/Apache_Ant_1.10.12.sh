#!/bin/bash
# ***********************************************************************
# Copyright: (c) Huawei Technologies Co., Ltd. 2022. All rights reserved.
# script for install Apache Ant 1.10.12
# version: 1.0.0
# change log:
# ***********************************************************************
set -eux
set -o pipefail

install_dir=$1
#check install files
ls apache-ant-1.10.12-bin.zip

[ -d "${install_dir}" ] && rm -rf ${install_dir}
mkdir -p ${install_dir}
unzip -o apache-ant-1.10.12-bin.zip
cp -fr apache-ant-1.10.12/* ${install_dir}

#set env
sed -i '/ANT_HOME/d' /etc/profile
echo "export ANT_HOME=${install_dir}" >> /etc/profile
echo 'export CLASSPATH=$ANT_HOME/lib:$CLASSPATH' >> /etc/profile
echo 'export PATH=$ANT_HOME/bin:$PATH' >> /etc/profile


ln -fs ${install_dir}/bin/ant /usr/local/bin/ant
ln -fs ${install_dir}/bin/antRun /usr/local/bin/antRun
ln -fs ${install_dir}/bin/antRun.pl /usr/local/bin/antRun.pl
ln -fs ${install_dir}/bin/complete-ant-cmd.pl /usr/local/bin/complete-ant-cmd.pl
ln -fs ${install_dir}/bin/runant.pl /usr/local/bin/runant.pl
ln -fs ${install_dir}/bin/runant.py /usr/local/bin/runant.py