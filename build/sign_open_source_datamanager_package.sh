#!/bin/bash
set -e
 
if [ $# -ne 3 ]; then
    echo "Usage: "
    echo "    ./sign_open_source_datamanager_package.sh <open-eBackup-package> <ROOT_KEY> <ROOT_CRT>"
    exit 1
fi
 
OPEN_EBACKUP_PACKAGE=$1
ROOT_KEY=$(realpath $2)
ROOT_CRT=$(realpath $3)
 
# shellcheck disable=SC2125
DATAMANAGER_SERVER_PACKAGE=open-eBackup_*_DataManager*.tgz
DATAMANAGER_SERVER_CHART=open-eBackup_DataManager_chart.tgz
 
permission_item() {
    echo "permission_item start"
 
    # 清理旧文件
    rm -f sha256sum_sync sha256sum_sync.cms
    # 初始化permission文件
    > permission
 
    # 添加固定文件权限
    echo "root:root 644 ./sha256sum_sync" >> permission
    echo "root:root 644 ./sha256sum_sync.cms" >> permission
 
    # 递归处理函数
    process_item() {
        local item=$1
        owner=$(stat -c "%U:%G" "$item")
        perm=$(stat -c "%a" "$item")
        echo "$owner $perm ./${item#./}" >> permission
 
        # 如果是目录则递归处理
        if [ -d "$item" ]; then
            find "$item" -mindepth 1 -maxdepth 1 -print0 | while IFS= read -r -d '' subitem; do
                process_item "$subitem"
            done
        fi
    }
 
    # 处理所有一级项目
    find . -mindepth 1 -maxdepth 1 -print0 | while IFS= read -r -d '' item; do
        process_item "$item"
    done
 
    echo "permission file is ok"
}
 
mkdir -p datamanager_server
tar xvf $OPEN_EBACKUP_PACKAGE -C datamanager_server

 
cd datamanager_server
mkdir -p image chart
tar xvf $DATAMANAGER_SERVER_PACKAGE -C image
tar xvf $DATAMANAGER_SERVER_CHART -C chart
 
cd image

permission_item
 
find . -type f ! -name 'sha256sum_sync' -exec sha256sum {} + > sha256sum_sync
openssl cms -sign -in sha256sum_sync -out sha256sum_sync.cms -inkey $ROOT_KEY -signer $ROOT_CRT -outform PEM
chown root:root sha256sum_sync sha256sum_sync.cms
chmod 644 sha256sum_sync sha256sum_sync.cms
tar zcvf ../$DATAMANAGER_SERVER_PACKAGE *
 
cd ../chart
 
permission_item
 
find . -type f ! -name 'sha256sum_sync' -exec sha256sum {} + > sha256sum_sync
openssl cms -sign -in sha256sum_sync -out sha256sum_sync.cms -inkey $ROOT_KEY -signer $ROOT_CRT -outform PEM
chown root:root sha256sum_sync sha256sum_sync.cms
chmod 644 sha256sum_sync sha256sum_sync.cms
tar zcvf ../$DATAMANAGER_SERVER_CHART *
 
cd ..
tar zcvf ../$DATAMANAGER_SERVER_PACKAGE *.tgz
 
cd ..
echo "当前工作目录: $(pwd)"
rm -r datamanager_server
 
echo "Sign Ok"