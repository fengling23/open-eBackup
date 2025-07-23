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

set -eux

share_path=$1
binary_path=$2

if [ $share_path == "" ];then
    echo "Share path is empty."
    exit 1
fi

if [ $binary_path == "" ];then
    echo "Binary path is empty."
    exit 1
fi

yum install -y nfs-utils cifs-utils | exit 1

echo "$" | sed "s#\/#\\\/#g"
sed -i '/$binary_path/d' /etc/exports  || exit 1
echo "$binary_path *(rw,sync,no_subtree_check,no_root_squash)" >>/etc/exports
systemctl restart nfs

sed -i '/open-eBackup/,+4d' /etc/samba/smb.conf
echo "[open-eBackup]
        comment = open-eBackup
        path = $binary_path
        create mask = 600
        read only = No" >> /etc/samba/smb.conf
systemctl restart samba
