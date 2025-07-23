#!/bin/bash
# build plugin framework
OBS_ROOT_DIR=$(cd "$(dirname ${BASH_SOURCE[0]})/.."; pwd)
FRAMEWORK_DIR=$(cd "${OBS_ROOT_DIR}/../../framework"; pwd)

function build_framework()
{
    if [ -z ${MODULE_BRANCH} ];then
        if [ -z "${branch}" ];then
            MODULE_BRANCH=master_OceanProtect_DataBackup
        else
            MODULE_BRANCH=${branch}
        fi
    fi
    sh ${FRAMEWORK_DIR}/build/download_module_from_cmc.sh "${MODULE_BRANCH}" "$@"
    if [ $? -ne 0 ];then
        return 1
    fi
    sed -i "s/PLUGIN_TYPE=0/PLUGIN_TYPE=1/g" ${FRAMEWORK_DIR}/build/common/common.sh
    sh ${FRAMEWORK_DIR}/build/build.sh "$@"
    local ret=$?
    sed -i "s/PLUGIN_TYPE=.*/PLUGIN_TYPE=0/g" ${FRAMEWORK_DIR}/build/common/common.sh
    exit $ret
}

build_framework "$@"
exit $?