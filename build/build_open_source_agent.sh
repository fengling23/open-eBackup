#!/bin/sh
# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
# If a copy of the MPL was not distributed with this file, You can obtain one at
# http://mozilla.org/MPL/2.0/.
#
# Copyright (c) [2024] Huawei Technologies Co.,Ltd.
#
# THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
# EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
# MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
set -eux

CUR_PATH=$(cd $(dirname $0);pwd)

# env params
export build_type="release"
export code_path="${CUR_PATH}/.."  # 开源代码存放路径
binary_path="${code_path}/../open-eBackup-bin" # 开源二进制文件存放路径
share_path=""

module="all"

sys_name=`uname -s`

# Get parameters
while getopts "p:m:i:" opt
do
    case $opt in
      m)
        module="$OPTARG" 
        ;;
      p)
        binary_path="$OPTARG"
        ;;
      i)
        share_path="$OPTARG"
        ;;
      *)
        echo "Invalid option."
        help
        exit 1
        ;;
    esac
done

export "binary_path=$(cd $binary_path;pwd)"
echo "module=$module"
echo "share_path=$share_path"
echo "binary_path=$binary_path"

if [ "$share_path" != "" ]; then
    if [ "$(mount | grep $share_path | grep $binary_path)" == "" ]; then
        if [ "$(uname -a |grep 'Linux')" != "" ]; then
            mount -t nfs $share_path $binary_path
        elif [ $(uname -a | grep "AIX") != "" ];then
            mount -o rw,bg,hard,nointr,rsize=262144,wsize=262144,timeo=600 $share_path $binary_path
        else
           "Not support the OS [`uname -a`]."
           exit 1
        fi
    fi
fi

if [ "$sys_name" = "Linux" ]; then
    arch="x86"
    if [ ! -z "$(uname -a|grep aarch64)" ];then
        arch="arm"
    fi
    os_type=""
    os_info=$(cat /etc/system-release)
    if [ ! -z "$(echo $os_info | grep 'CentOS release 6')" ];then
        os_type="CentOS-6"
    elif [ ! -z "$(echo $os_info | grep 'CentOS.* release 7')" ];then
        os_type="CentOS-7"
    elif [ ! -z "$(echo $os_info | grep 'openEuler.* release 20')" ];then
        os_type="openEuler-20"
    fi
fi

# build agent
build_agent()
{
    echo "Start to build Agent..."
    if [ "$sys_name" = "Linux" ] && [ "$arch" == "x86" -a "$os_type" == "CentOS-7" ]; then
        echo "Ignore the os:$os_type - $arch"
        return
    fi
    sh "$code_path"/src/ProtectAgent/component/protectagent/protectagent/Agent/ci/script/build_opensource.sh || exit 1
    echo "Build Agent success."
}

# build file
build_file()
{
    echo "Start to build FilePlugin..."
    if [ "$sys_name" = "Linux" ]; then
        if [ "$arch" == "arm" -a "$os_type" == "openEuler-20" ];then
            sh ${code_path}/src/AppPlugins/file/CI/script/build_opensource.sh || exit 1
        elif [ "$arch" == "x86" -a "$os_type" == "CentOS-6" ];then
            sh ${code_path}/src/AppPlugins/file/CI/script/build_opensource.sh || exit 1
        else
            echo "Ignore the os:$os_type - $arch"
            return
        fi
    elif [ "$sys_name" = "AIX" ]; then
        sh ${code_path}/src/AppPlugins/file/CI/script/build_opensource.sh || exit 1
    else
        echo "Ignore the os name :$sys_name"
        return
    fi

    echo "Build FilePlugin success."
}

# build nas
build_nas()
{
    echo "Start to build nasPlugin..."
    if [ "$sys_name" != "Linux" ]; then
        echo "Ignore the os: $sys_name"
        return
    fi

    if [ "$arch" == "arm" -a "$os_type" == "CentOS-7" ];then
        sh ${code_path}/src/AppPlugins/nas/CI/script/build_opensource.sh || exit 1
    elif [ "$arch" == "x86" -a "$os_type" == "CentOS-7" ];then
        sh ${code_path}/src/AppPlugins/nas/CI/script/build_opensource.sh || exit 1
    else
        echo "Ignore the os:$os_type - $arch"
        return
    fi
    echo "Build nasPlugin success."
}

# build object
build_object() 
{
    echo "Start to build FilePlugin..."
    if [ "$sys_name" != "Linux" ]; then
        echo "Ignore the os: $sys_name"
        return
    fi

    if [ "$arch" == "arm" -a "$os_type" == "CentOS-7" ];then
        sh ${code_path}/src/AppPlugins/obs/CI/script/build_opensource.sh || exit 1
    elif [ "$arch" == "x86" -a "$os_type" == "CentOS-7" ];then
        sh ${code_path}/src/AppPlugins/obs/CI/script/build_opensource.sh || exit 1
    else
        echo "Ignore the os:$os_type - $arch"
        return
    fi
    echo "Build FilePlugin success."
}

# build genaradb
build_database()
{
    echo "Start to build GeneralDBPlugin..."
    if [ "$sys_name" = "Linux" ]; then
        if [ "$arch" == "arm" -a "$os_type" == "openEuler-20" ];then
            sh ${code_path}/src/AppPlugins/database/CI/script/build_opensource.sh || exit 1
        elif [ "$arch" == "x86" -a "$os_type" == "CentOS-6" ];then
            sh ${code_path}/src/AppPlugins/database/CI/script/build_opensource.sh || exit 1
        else
            echo "Ignore the os:$os_type - $arch"
            return
        fi
    elif [ "$sys_name" = "AIX" ]; then
        sh ${code_path}/src/AppPlugins/file/CI/script/build_opensource.sh || exit 1
    else
        echo "Ignore the os name :$sys_name"
        return
    fi
    echo "Build GeneralDBPlugin success."
}

# build virtulization
build_virtualization()
{
    echo "Start to build VirtualizationPlugin..."

    if [ "$sys_name" != "Linux" ]; then
        echo "Ignore the os: $sys_name"
        return
    fi

    if [ "$arch" == "arm" -a "$os_type" == "openEuler-20" ];then
        sh ${code_path}/src/AppPlugins/virtualization/CI/script/build_opensource.sh || exit 1
    elif [ "$arch" == "x86" -a "$os_type" == "CentOS-7" ];then
        sh ${code_path}/src/AppPlugins/virtualization/CI/script/build_opensource.sh || exit 1
    else
        echo "Ignore the os:$os_type - $arch"
        return
    fi
    echo "Build VirtualizationPlugin success."
}

# Help
help()
{
    echo "sh build_open_source_agent.sh  -m <module> -p <binary path>"
    echo "  -m: The module will be compiled."
    echo "  -p: The binary package path of open-eBackup."
}


case $module in
    "agent")
        build_agent
        ;;
    "file")
        build_file
        ;;
    "nas")
        build_nas
        ;;
    "object")
        build_object
        ;;
    "database")
        build_database
        ;;
    "virtualization")
        build_virtualization
        ;;
    *)
        build_agent
        build_file
        build_nas
        build_object
        build_database
        build_virtualization
        ;;
esac
