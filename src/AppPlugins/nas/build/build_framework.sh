#!/bin/bash
# build plugin framework
FILE_ROOT_DIR=$(cd "$(dirname ${BASH_SOURCE[0]})/.."; pwd)
FRAMEWORK_DIR=$(cd "${FILE_ROOT_DIR}/../../framework"; pwd)
MODULE_PATH=$(cd "${FILE_ROOT_DIR}/../../Module"; pwd)
build_type=$1
function build_framework()
{
    if [ -z ${MODULE_BRANCH} ];then
        if [ -z "${branch}" ];then
            MODULE_BRANCH=master_OceanProtect_DataBackup
        else
            MODULE_BRANCH=${branch}
        fi
    fi
    if [ "${build_type}" = "ASAN" ] || [ "${build_type}" = "TSAN" ];then
        sh ${MODULE_PATH}/build/download_3rd.sh
        sh ${MODULE_PATH}/build/build_module.sh "-type=${build_type}" -NAS=ON
    else
        sh ${FRAMEWORK_DIR}/build/download_module_from_cmc.sh "${MODULE_BRANCH}"
    fi
    if [ $? -ne 0 ];then
        return 1
    fi
    sed -i "s/PLUGIN_TYPE=0/PLUGIN_TYPE=1/g" ${FRAMEWORK_DIR}/build/common/common.sh
    sh ${FRAMEWORK_DIR}/build/build.sh "${build_type}"
    local ret=$?
    sed -i "s/PLUGIN_TYPE=.*/PLUGIN_TYPE=0/g" ${FRAMEWORK_DIR}/build/common/common.sh
    exit $ret
}

build_framework
exit $?