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

SYS_NAME=`uname -s`

CURRENT_DIR=$(cd "$(dirname $0)" && pwd)

AGENT_ROOT=$CURRENT_DIR/..
PLATFORM_DIR=$AGENT_ROOT/platform
PLATFORM_SECUREC_DIR=$PLATFORM_DIR/securec
PLATFORM_KMC_DIR=$PLATFORM_DIR/kmc

# $1: pkg path
# $2: pkg unzip dir
# $3: target dir
# $4: name
PreparePlatform()
{
    PKG_PATH=$1
    PKG_DIR_NAME=$2
    TARGET_DIR=$3
    MODULE_NAME=$4

    if [ ! -f $PKG_PATH ]; then
        echo "$MODULE_NAME package not found: $PKG_PATH"
        return 1
    fi

    if [ ! -d "$TARGET_DIR" ]; then
        mkdir $TARGET_DIR
    fi

    if [ -d "$PLATFORM_DIR/$PKG_DIR_NAME" ]; then
        rm -rf $PLATFORM_DIR/$PKG_DIR_NAME/*
    fi

    cd $PLATFORM_DIR

    tar -zxf $PKG_PATH

    cp -rf $PLATFORM_DIR/$PKG_DIR_NAME/* $TARGET_DIR

    rm -rf $PLATFORM_DIR/$PKG_DIR_NAME

    echo "Prepare platform $MODULE_NAME success."
}

main()
{
    if [ "$SYS_NAME" != "Linux" ]; then
        echo "Not linux."
        return 0
    fi

    if [ ! -d "$PLATFORM_DIR" ]; then
        echo "No platform dir $PLATFORM_DIR."
        return 1
    fi

    PreparePlatform "$PLATFORM_DIR/SecureCLib_rel.tar.gz" "SecureCLib_rel" "$PLATFORM_SECUREC_DIR" "recurec"
    if [ $? != 0 ]; then
        echo "Prepare securec fail."
        return 1
    fi

    PreparePlatform "$PLATFORM_DIR/KMCV3_rel.tar.gz" "KMCV3_rel" "$PLATFORM_KMC_DIR" "kmc"
    if [ $? != 0 ]; then
        echo "Prepare kmc fail."
        return 1
    fi
}

main $*
