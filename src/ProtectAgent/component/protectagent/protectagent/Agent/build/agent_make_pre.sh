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

sys=`uname -s`
if [ "$sys" = "SunOS" ]; then
    AWK=nawk
else
    AWK=awk
fi

CURRENT_DIR=$(cd "$(dirname $0)" && pwd)

AGENT_ROOT=$CURRENT_DIR/..
THRIFT_BIN_DIR=${AGENT_ROOT}/open_src/thrift/.libs/bin

PrepareThriftTool()
{
    if [ ! -d "${THRIFT_BIN_DIR}" ]; then
        echo "Thrift bin path not exists."
        exit 1
    fi

    if [ ! -f "${THRIFT_BIN_DIR}/thrift" ]; then
        echo "Thrift binary not exists"
        exit 1
    fi

    chmod 777 ${THRIFT_BIN_DIR}/thrift
}

# Agent框架thrift
GenerateXbsaThriftCPP()
{
    cd ${THRIFT_BIN_DIR}
    cp -f ${AGENT_ROOT}/src/src/apps/dws/XBSAServer/xbsa.thrift .
    DEFAULT_DIR=gen-cpp
    if [ -d "${DEFAULT_DIR}" ]; then
        rm -rf ${DEFAULT_DIR}
    fi

    ./thrift -r -gen cpp xbsa.thrift >> ./build_make.log 2>&1
    main_result=$?
    if [ ${main_result} -ne 0 ]; then
        echo "Generate xbsa thrift cpp failed."
        exit ${main_result}
    fi

    if [ ! -d "${DEFAULT_DIR}" ]; then
        echo "Generate thrift cpp failed."
        exit 1
    fi

    # 将skeleton.cpp改名为skeleton.cpp.bak，不拷贝到源代码目录
    FILENAME=`ls ${DEFAULT_DIR}/*skeleton.cpp`
    NEW_FILE_NAME=$(echo ${DEFAULT_DIR}/$(basename ${FILENAME}).bak)
    mv  ${FILENAME} ${NEW_FILE_NAME}
    # 拷贝到server端
    cp -f ${DEFAULT_DIR}/*.h  ${AGENT_ROOT}/src/inc/apps/dws/XBSAServer
    cp -f ${DEFAULT_DIR}/*.cpp ${AGENT_ROOT}/src/src/apps/dws/XBSAServer
    # 拷贝到公共
    cp -f ${DEFAULT_DIR}/*.h  ${AGENT_ROOT}/src/inc/xbsaclientcomm
    cp -f ${DEFAULT_DIR}/*.cpp ${AGENT_ROOT}/src/src/apps/xbsaclientcomm
}


# Agent框架thrift
GenerateFrameThriftCPP()
{
    echo "generate frame thrift code"

    DEFAULT_DIR=gen-cpp
    THRIFT_SERVICE_DIR=${AGENT_ROOT}/src/src/servicecenter/thrift
    THRIFT_SERVICE_OUTPUT=${AGENT_ROOT}/src/src/servicecenter/thrift/${DEFAULT_DIR}
    rm -rf ${THRIFT_SERVICE_OUTPUT}

    ${THRIFT_BIN_DIR}/thrift -o ${THRIFT_SERVICE_DIR} -r -gen cpp ${THRIFT_SERVICE_DIR}/ApplicationProtectBaseDataType.thrift
    main_result=$?
    if [ ${main_result} -ne 0 ];then
        echo "ApplicationProtectBaseDataType.thrift gen fail, ${main_result}"
        exit ${main_result}
    fi

    ${THRIFT_BIN_DIR}/thrift -o ${THRIFT_SERVICE_DIR} -r -gen cpp ${THRIFT_SERVICE_DIR}/ApplicationProtectFramework.thrift
    main_result=$?
    if [ ${main_result} -ne 0 ];then
        echo "ApplicationProtectFramework.thrift gen fail"
        exit ${main_result}
    fi

    ${THRIFT_BIN_DIR}/thrift -o ${THRIFT_SERVICE_DIR} -r -gen cpp ${THRIFT_SERVICE_DIR}/ApplicationProtectPlugin.thrift
    main_result=$?
    if [ ${main_result} -ne 0 ];then
        echo "ApplicationProtectPlugin.thrift gen fail"
        exit ${main_result}
    fi

    FILENAMES=`ls ${THRIFT_SERVICE_OUTPUT}/*skeleton.cpp`
    for FILENAME in $FILENAMES;
    do
        rm -f "${FILENAME}"
    done

    # 拷贝到server端
    cp -f ${THRIFT_SERVICE_OUTPUT}/*.h  ${AGENT_ROOT}/src/inc/apps/appprotect/plugininterface
    cp -f ${THRIFT_SERVICE_OUTPUT}/*.cpp ${AGENT_ROOT}/src/src/apps/appprotect/plugininterface

    echo "#########################################################"
    echo "   generate frame thrift cpp succ."
    echo "#########################################################"
}

GenerateDB()
{
    if [ ! -d ${AGENT_ROOT}/db ]
    then
        mkdir -p ${AGENT_ROOT}/db
        chmod 755 ${AGENT_ROOT}/db
        echo "mkdir ${AGENT_ROOT}/db"
    fi

    if [ ! -d "${AGENT_ROOT}/selfdevelop" ]; then
        mkdir -p ${AGENT_ROOT}/selfdevelop
        chmod 755 ${AGENT_ROOT}/selfdevelop
        echo "mkdir ${AGENT_ROOT}/selfdevelop"
    fi

    if [ ! -f "${AGENT_ROOT}/db/AgentDB.db" ]; then
        mkdir -p ${AGENT_ROOT}/db
        chmod 755 ${AGENT_ROOT}/db

        sqlite3 ${AGENT_ROOT}/selfdevelop/AgentDB.db "`cat ${AGENT_ROOT}/build/create_table.sql`"
        if [ $? -ne 0 ]; then
            echo "Create agent DB failed."
            exit 1
        fi
        cp ${AGENT_ROOT}/selfdevelop/AgentDB.db ${AGENT_ROOT}/db
        echo "Agent db created successfully."
    fi

    if [ ! -f "${AGENT_ROOT}/db/DwsDB.db" ]; then
        if [ "$1" != "sanclient" ]; then
            sqlite3 ${AGENT_ROOT}/selfdevelop/DwsDB.db "`cat ${AGENT_ROOT}/build/create_dws_table.sql`"
            if [ $? -ne 0 ]; then
                echo "Create dws DB failed."
                exit 1
            fi
            cp ${AGENT_ROOT}/selfdevelop/DwsDB.db ${AGENT_ROOT}/db
        fi
        cp -rf "${AGENT_ROOT}/bin/install/Linux/ProtectClient-E/upgrade" "${AGENT_ROOT}/db"
        echo "dws db created successfully."
    fi
}

CreatePythonExecutableFile()
{
    if [ $sys != "Linux" ]; then
        return 0
    fi
    pyinstaller -v
    if [ $? -ne 0 ]; then
        echo "Not install pyinstaller."
        exit 1
    fi

    if ls ${AGENT_ROOT}/open_src/zlib/.libs/lib/ | grep "^libz.so.1."; then
        cd ${AGENT_ROOT}/open_src/zlib/.libs/lib/
        zlib_name=`ls libz.so.1.*`
        cp -rf ${AGENT_ROOT}/open_src/zlib/.libs/lib/${zlib_name} /usr/lib64/
        cd /usr/lib64/
        ln -snf ${zlib_name} libz.so.1
        if [ ! -h "/lib64" ]; then
            cp -rf ${AGENT_ROOT}/open_src/zlib/.libs/lib/${zlib_name} /lib64/
            cd /lib64/
            ln -snf ${zlib_name} libz.so.1
        fi
    fi

    cd ${AGENT_ROOT}/bin/install/Linux/ProtectClient-E
    pyinstaller -F update_json_file.py
    if [ ! -f ${AGENT_ROOT}/bin/install/Linux/ProtectClient-E/dist/update_json_file ]; then
        echo "Not Create update_json_file execute file."
        exit 1
    fi
    echo "Create update_json_file execute file success."

    cd ${AGENT_ROOT}/bin/shell
    pyinstaller -F CreateDataturbolink.py
    if [ ! -f ${AGENT_ROOT}/bin/shell/dist/CreateDataturbolink ]; then
        echo "Not Create Dataturbo link execute file."
        exit 1
    fi
    echo "Create Dataturbo link execute file success."
}

main()
{
    PrepareThriftTool

    GenerateXbsaThriftCPP

    GenerateFrameThriftCPP

    GenerateDB

    CreatePythonExecutableFile
}

main $*
