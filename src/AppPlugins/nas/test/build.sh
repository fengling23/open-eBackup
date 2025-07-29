#!/bin/bash
SCRIPT_PATH=$(dirname ${BASH_SOURCE[0]})
CURRENT_DIR=$(cd "${SCRIPT_PATH}"; pwd)
NAS_HOME=$(cd "${CURRENT_DIR}/.."; pwd)
ROOT_DIR=$(cd "${NAS_HOME}/../.."; pwd)
BUILD_DIR=$(cd "${NAS_HOME}/CI/script"; pwd)
TEST_DIR=$(cd "${NAS_HOME}/test"; pwd)

if [ -z "${MODULE_ROOT_PATH}" ];then
    MODULE_ROOT_PATH=${NAS_HOME}/../../Module
fi
if [ ! -d "${MODULE_ROOT_PATH}" ];then
    MODULE_ROOT_PATH=$(cd "${MODULE_ROOT_PATH}"; pwd)
fi
if [ ! -d "${MODULE_ROOT_PATH}" ];then
    echo "ERROR: Module path no exist"
    exit 1
fi

DT_UTILS_DIR=$(cd "${MODULE_ROOT_PATH}/dt_utils"; pwd)
BUILD_TYPE=$1
if [ -z "${BUILD_TYPE}" ];then
    BUILD_TYPE="LLT"
fi

function clean_test()
{
    rm -rf ${NAS_HOME}/build-cmake
    rm -rf ${TEST_DIR}/build
    rm -rf ${TEST_DIR}/bin
    rm -rf ${TEST_DIR}/log
}

function compile_file()
{
    if [ -d ${NAS_HOME}/build-cmake ] && [ -d ${ROOT_DIR}/FS_Backup/build-cmake ]  \
        && [ -f ${MODULE_ROOT_PATH}/dt_utils/gmock/googletest-release/lib/libgmock.a ];then
        echo "INFO: Already compiled"
        return 0
    fi

    sh ${BUILD_DIR}/build.sh "${BUILD_TYPE}"
    if [ $? -ne 0 ];then
        echo "ERROR: Compile backup failed"
        exit 1
    fi
    echo "INFO: Compile backup successfully"
    return 0
}

function build_dtutils()
{
    # note: 如果已存在编译生成文件则不会重复编译
    sh ${DT_UTILS_DIR}/mockcpp/build/build.sh
}

function build_file_test()
{
    cd ${TEST_DIR}
    mkdir -p "${TEST_DIR}/build"
    cd "${TEST_DIR}/build"

    # cmake & make
    if [ -d "${MODULE_ROOT_PATH}" ];then
        COMPILE_PARA="-DMODULE_ROOT_PATH=${MODULE_ROOT_PATH}"
    fi
    if [ X$BUILD_TYPE == XDTFUZZ ];then
        COMPILE_PARA="-D DTFUZZ=ON $COMPILE_PARA"
    fi
    cmake  ${COMPILE_PARA} ..
    numProc=$(cat /proc/cpuinfo | grep processor | wc -l)
    make -j${numProc}
    if [ $? -ne 0 ]; then
        echo "ERROR: make error"
        exit 1
    fi
}

function main()
{
    if [ X$1 == Xclean ];then
        clean_test
        exit 0
    fi

    compile_file
    if [ $? -ne 0 ];then
        exit 1
    fi
    build_dtutils
    build_file_test
    local ret=$?
    echo "Compile backup LLT code success"
    return $ret
}

main "$@"
exit $?

