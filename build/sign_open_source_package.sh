#!/bin/bash
set -ex

if [ $# -ne 3 ]; then
    echo "Usage: "
    echo "    ./sign_open_source_package.sh <open-eBackup-package> <ROOT_KEY> <ROOT_CRT>"
    exit 1
fi

OPEN_EBACKUP_PACKAGE=$1
ROOT_KEY=$(realpath $2)
ROOT_CRT=$(realpath $3)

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

unzip $OPEN_EBACKUP_PACKAGE

MASTER_SERVER_PACKAGE=open-eBackup_*_MasterServer.tgz
MASTER_SERVER_CHART=open-eBackup_MasterServer_chart.tgz
MEDIA_SERVER_PACKAGE=open-eBackup_*_MediaServer.tgz
MEDIA_SERVER_CHART=open-eBackup_MediaServer_chart.tgz

mkdir -p master_server media_server
tar xvf $MASTER_SERVER_PACKAGE -C master_server
tar xvf $MEDIA_SERVER_PACKAGE -C media_server

cd master_server
mkdir -p image chart
tar xvf $MASTER_SERVER_PACKAGE -C image
tar xvf $MASTER_SERVER_CHART -C chart

cd image

permission_item

find . -type f ! -name 'sha256sum_sync' -exec sha256sum {} + > sha256sum_sync
openssl cms -sign -in sha256sum_sync -out sha256sum_sync.cms -inkey $ROOT_KEY -signer $ROOT_CRT -outform PEM
chown root:root sha256sum_sync sha256sum_sync.cms
chmod 644 sha256sum_sync sha256sum_sync.cms
tar zcvf ../$MASTER_SERVER_PACKAGE *

cd ../chart

permission_item

find . -type f ! -name 'sha256sum_sync' -exec sha256sum {} + > sha256sum_sync
openssl cms -sign -in sha256sum_sync -out sha256sum_sync.cms -inkey $ROOT_KEY -signer $ROOT_CRT -outform PEM
chown root:root sha256sum_sync sha256sum_sync.cms
chmod 644 sha256sum_sync sha256sum_sync.cms
tar zcvf ../$MASTER_SERVER_CHART *

cd ..
tar zcvf ../$MASTER_SERVER_PACKAGE *.tgz

cd ../media_server
mkdir -p image chart
tar xvf $MEDIA_SERVER_PACKAGE -C image
tar xvf $MEDIA_SERVER_CHART -C chart

cd image

permission_item

find . -type f ! -name 'sha256sum_sync' -exec sha256sum {} + > sha256sum_sync
openssl cms -sign -in sha256sum_sync -out sha256sum_sync.cms -inkey $ROOT_KEY -signer $ROOT_CRT -outform PEM
chown root:root sha256sum_sync sha256sum_sync.cms
chmod 644 sha256sum_sync sha256sum_sync.cms
tar zcvf ../$MEDIA_SERVER_PACKAGE *

cd ../chart

permission_item

find . -type f ! -name 'sha256sum_sync' -exec sha256sum {} + > sha256sum_sync
openssl cms -sign -in sha256sum_sync -out sha256sum_sync.cms -inkey $ROOT_KEY -signer $ROOT_CRT -outform PEM
chown root:root sha256sum_sync sha256sum_sync.cms
chmod 644 sha256sum_sync sha256sum_sync.cms
tar zcvf ../$MEDIA_SERVER_CHART *

cd ..
tar zcvf ../$MEDIA_SERVER_PACKAGE *.tgz

cd ..
zip $OPEN_EBACKUP_PACKAGE $MASTER_SERVER_PACKAGE $MEDIA_SERVER_PACKAGE

rm -f $MASTER_SERVER_PACKAGE $MEDIA_SERVER_PACKAGE
rm -r master_server media_server

echo "Sign Ok"
