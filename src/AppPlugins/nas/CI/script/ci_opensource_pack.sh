#!/bin/bash
CURRENT_DIR=$(cd "$(dirname ${BASH_SOURCE[0]})"; pwd)
FRAMEWORK_DIR=$(cd "${CURRENT_DIR}/../../../../framework"; pwd)
source ${FRAMEWORK_DIR}/build/common/common.sh

OUTPUT_DIR=$1
if [ -z ${OUTPUT_DIR} ];then
    log_echo "ERROR" "Please provide a destination path!"
    exit 1
fi
log_echo "INFO" "Start to compile nas plugin package!"
cpu_type=$(uname -m)
NAS_PKG_DIR=${OUTPUT_DIR}/Plugins/Linux/${cpu_type}
## 调用pack.sh脚本编译打包插件，插件安装包存放在framework/output_pkg
sh ${CURRENT_DIR}/pack.sh
if [ $? -ne 0 ];then
    log_echo "ERROR" "compile nas failed!"
    exit 1
fi

## 拷贝安装包至指定目录
mkdir -p ${NAS_PKG_DIR}
cp -f ${PLUGIN_PACKAGE_PATH}/* ${NAS_PKG_DIR}
log_echo "INFO" "Copy nas plugin package success!"
