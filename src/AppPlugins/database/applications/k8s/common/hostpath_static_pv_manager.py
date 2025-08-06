#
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
#

import copy
import time
from typing import Dict, Optional

from k8s.common.kubernetes_client.k8s_api_class_core.k8s_persistent_volume_api import \
    ResourcePersistentVolume
from k8s.common.kubernetes_client.struct import ClusterAuthentication
from k8s.common.const import PREFIX
from k8s.common.label_const import LabelConst
from k8s.logger import log


class HostPathStaticPVManager:
    """HostPath 静态 PV 管理器 - 专门用于 HostPath 静态 PV 的创建和管理"""
    
    def __init__(self, cluster_authentication: ClusterAuthentication, task_id: str):
        self.cluster_authentication = cluster_authentication
        self.task_id = task_id
        self.pv_api = ResourcePersistentVolume(cluster_authentication)
        self.created_pvs = []  # 存储创建的 PV 名称

    def _wait_for_pv_available(self, pv_name: str, timeout: int = 10) -> bool:
        """等待 PV 变为 Available 状态"""
        for _ in range(timeout):
            try:
                pv = self.pv_api.read(pv_name)
                if pv and getattr(pv.status, 'phase', None) == 'Available':
                    return True
            except Exception:
                pass
            time.sleep(1)
        return False

    def create_hostpath_pv_from_template(self, pv_body: Dict, new_pv_name: str) -> bool:
        """
        基于模板创建新的 HostPath PV（用于恢复场景）
        
        :param pv_body: 原始 PV 的 body 模板
        :param new_pv_name: 新 PV 的名称
        :return: 是否创建成功
        """
        try:
            # 深拷贝 PV body 避免修改原始数据
            pv_body_copy = copy.deepcopy(pv_body)
            
            # 更新 PV 名称
            pv_body_copy['metadata']['name'] = new_pv_name
            
            # 添加管理标签
            if 'labels' not in pv_body_copy['metadata']:
                pv_body_copy['metadata']['labels'] = {}
            
            pv_body_copy['metadata']['labels'].update({
                LabelConst.DPA_BACKUP_POD_COMMON_KEY: LabelConst.DPA_BACKUP_POD_COMMON_VALUE,
                LabelConst.DPA_BACKUP_POD_TASK_KEY: self.task_id,
                "dpa-restore-hostpath": "true"
            })
            
            # 清除 claimRef，允许新的绑定
            if 'spec' in pv_body_copy:
                pv_body_copy['spec'].pop('claimRef', None)
                # 确保回收策略为 Delete
                pv_body_copy['spec']['persistentVolumeReclaimPolicy'] = 'Delete'

                # 当storageClassName存在时将其置为空，兼容手动创建pv有classname的情况
                if 'storageClassName' in pv_body_copy['spec']:
                    pv_body_copy['spec']['storageClassName'] = ''
            
            # 创建 PV
            self.pv_api.create(pv_body_copy)
            
            if self._wait_for_pv_available(new_pv_name):
                log.info(f'[HostPathStaticPV] Successfully created PV: {new_pv_name}')
                self.created_pvs.append(new_pv_name)
                return True
            else:
                log.error(f"[HostPathStaticPV] PV {new_pv_name} not available after creation")
                return False
                
        except Exception as e:
            log.error(f"[HostPathStaticPV] Failed to create PV {new_pv_name}: {e}")
            return False

    @staticmethod
    def is_hostpath_pv(pv_body: Dict) -> bool:
        """
        判断 PV 是否为 HostPath 类型
        
        :param pv_body: PV 的 body
        :return: 是否为 HostPath 类型
        """
        spec = pv_body.get("spec", {})
        return "hostPath" in spec

    def cleanup_pvs(self):
        """清理创建的所有静态 PV"""
        for pv_name in self.created_pvs:
            try:
                self.pv_api.delete(pv_name)
                log.info(f"[HostPathStaticPV] Cleaned up PV: {pv_name}")
            except Exception as e:
                log.warning(f"[HostPathStaticPV] Failed to cleanup PV {pv_name}: {e}")
        
        self.created_pvs.clear()

    def get_created_pvs(self) -> list:
        """获取创建的 PV 列表"""
        return self.created_pvs.copy() 