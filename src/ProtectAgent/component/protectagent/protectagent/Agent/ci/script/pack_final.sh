#!/bin/bash
set -ex

CUR_PATH=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
BASE_PATH=${CUR_PATH}/../../../

if [ -z ${branch} ]; then
    echo "Please specify build branch!"
    exit 1
fi

if [ -z "${componentVersion}" ]; then
    componentVersion="1.1.0"
fi
echo "Component Version:${componentVersion}"

if [ -z "$BUILD_PKG_TYPE" ]; then
    BUILD_PKG_TYPE=$1
fi
echo BUILD_PKG_TYPE=${BUILD_PKG_TYPE}

# 拷贝自研软件包
if [ "$BUILD_PKG_TYPE" = "OceanCyber" ]; then
    find ${BASE_PATH}/temp/ -maxdepth 1 -name "protectclient*Linux*.tar.xz"  -exec cp -f "{}" "${BASE_PATH}/final_pkg/ProtectClient-e" \;
else
    find ${BASE_PATH}/temp/ -maxdepth 1 -name "protectclient*Linux*.tar.xz"  -exec cp -f "{}" "${BASE_PATH}/final_pkg/ProtectClient-e" \;
    find ${BASE_PATH}/temp/ -maxdepth 1 -name "protectclient*.tar.gz"  -exec cp -f "{}" "${BASE_PATH}/final_pkg/ProtectClient-e" \;
    find ${BASE_PATH}/temp/ -maxdepth 1 \( -name "protectclient*.tar.xz" -a ! -name "protectclient*Linux*.tar.xz" \) -exec cp -f "{}" "${BASE_PATH}/final_pkg/ProtectClient-e" \;
    find ${BASE_PATH}/temp/ -maxdepth 1 -name "sanclient*.tar.xz" -exec cp -f "{}" "${BASE_PATH}/final_pkg/ProtectClient-e" \;
    find ${BASE_PATH}/temp/ -maxdepth 1 -name "protectclient*Windows*.zip" -exec cp -f "{}" "${BASE_PATH}/final_pkg/ProtectClient-e" \;
fi
# 复制文件，打包到ZIP
cp -rf ${BASE_PATH}/Agent/ci/script/package.json ${BASE_PATH}/

# 修改package.json 版本号
sh ${BASE_PATH}/Agent/ci/script/set_package_version.sh ${BASE_PATH}/package.json  ${MS_IMAGE_TAG} ${Version}

#sha256 files
mv ${BASE_PATH}/package.json ${BASE_PATH}/final_pkg/
cd ${BASE_PATH}/final_pkg/ && find -type f | xargs sha256sum >../sha256sum_sync
mv ../sha256sum_sync .
echo "agent files sha256 finish"

cd ${BASE_PATH}/final_pkg
zip -r DataProtect_${Version}_client.zip ./*

echo "agent pack finish"
