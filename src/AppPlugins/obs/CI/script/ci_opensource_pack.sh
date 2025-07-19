#!/bin/bash
CURRENT_DIR=$(cd "$(dirname ${BASH_SOURCE[0]})"; pwd)
FRAMEWORK_DIR=$(cd "${CURRENT_DIR}/../../../../framework"; pwd)
source ${FRAMEWORK_DIR}/build/common/common.sh

OUTPUT_DIR=$1
if [ -z ${OUTPUT_DIR} ];then
    log_echo "ERROR" "Please provide a destination path!"
    exit 1
fi
log_echo "INFO" "Start to compile obs plugin package!"
cpu_type=$(uname -m)
OBS_PKG_DIR=${OUTPUT_DIR}/Plugins/Linux/${cpu_type}
## 调用pack.sh脚本编译打包插件，插件安装包存放在framework/output_pkg
sh ${CURRENT_DIR}/pack.sh
if [ $? -ne 0 ];then
    log_echo "ERROR" "compile obs failed!"
    exit 1
fi

## 拷贝安装包至指定目录
mkdir -p ${OBS_PKG_DIR}
cp -f ${PLUGIN_PACKAGE_PATH}/* ${OBS_PKG_DIR}
log_echo "INFO" "Copy obs plugin package success!"
