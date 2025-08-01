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

import os
import re
from typing import List, Dict, Optional, Tuple

from k8s.common.kubernetes_client.k8s_api_class_core.k8s_persistent_volume_claim_api import \
    ResourcePersistentVolumeClaim
from k8s.common.kubernetes_client.k8s_api_class_core.k8s_persistent_volume_api import \
    ResourcePersistentVolume
from k8s.common.kubernetes_client.k8s_api_class_core.k8s_pod_api import ResourcePod
from k8s.common.kubernetes_client.struct import ClusterAuthentication
from k8s.common.const import PREFIX
from k8s.common.label_const import LabelConst
from k8s.logger import log


class HostPathPvcManager:
    """HostPath PVC 管理器，用于处理没有 CSI 快照能力的 hostpath PVC"""

    def __init__(self, cluster_authentication: ClusterAuthentication, namespace: str, task_id: str,
                 hostpath_storage_class_manager=None):
        self.cluster_authentication = cluster_authentication
        self.namespace = namespace
        self.task_id = task_id
        self.pvc_api = ResourcePersistentVolumeClaim(cluster_authentication)
        self.pv_api = ResourcePersistentVolume(cluster_authentication)
        self.pod_api = ResourcePod(cluster_authentication)
        self.temp_pvc_list = []  # 存储创建的临时 PVC 名称
        # 优雅注入 StorageClassManager
        if hostpath_storage_class_manager is None:
            from k8s.common.hostpath_storage_class_manager import HostPathStorageClassManager
            self.hostpath_storage_class_manager = HostPathStorageClassManager(cluster_authentication, task_id)
        else:
            self.hostpath_storage_class_manager = hostpath_storage_class_manager

    def is_hostpath_pvc(self, pvc_name: str) -> Tuple[bool, Optional[str]]:
        """
        判断是否为 hostpath PVC
        :param pvc_name: PVC 名称
        :return: (是否为 hostpath, hostpath 路径)
        """
        try:
            pvc = self.pvc_api.read(pvc_name, self.namespace)
            if not pvc.spec.volume_name:
                return False, None

            pv = self.pv_api.read(pvc.spec.volume_name)
            if not pv.spec.host_path:
                return False, None

            host_path = pv.spec.host_path.path
            log.info(f"Found hostpath PVC: {pvc_name}, path: {host_path}")

            return True, host_path

        except Exception as e:
            log.warning(f"Failed to check hostpath PVC {pvc_name}: {e}")
            return False, None

    def _wait_for_storage_class(self, storage_class_name, timeout=10):
        import time
        for _ in range(timeout):
            try:
                sc = self.hostpath_storage_class_manager.storage_class_api.read(storage_class_name)
                if sc:
                    return True
            except Exception:
                pass
            time.sleep(1)
        return False

    def _wait_for_pv(self, pv_api, pv_name, timeout=10):
        import time
        for _ in range(timeout):
            try:
                pv = pv_api.read(pv_name)
                if pv and getattr(pv.status, 'phase', None) == 'Available':
                    return True
            except Exception:
                pass
            time.sleep(1)
        return False

    def _wait_for_pvc(self, pvc_api, namespace, pvc_name, timeout=15):
        import time
        for _ in range(timeout):
            try:
                pvc = pvc_api.read(pvc_name, namespace)
                if pvc and getattr(pvc.status, 'phase', None) == 'Bound':
                    return True
            except Exception:
                pass
            time.sleep(1)
        return False

    def create_readonly_temp_pvc(self, original_pvc_name: str, host_path: str) -> Optional[str]:
        """
        为 hostpath PVC 创建只读的临时 PVC
        :param original_pvc_name: 原始 PVC 名称
        :param host_path: hostpath 路径
        :return: 临时 PVC 名称
        """
        try:
            log.info(f"[HostPathPVC] Start creating readonly temp PVC for {original_pvc_name}, host_path: {host_path}")
            # 获取原始 PVC 信息
            original_pvc = self.pvc_api.read(original_pvc_name, self.namespace)
            temp_pvc_name = f"{PREFIX.HOSTPATH_TEMP_PVC_PREFIX}-{self.task_id[-8:]}-{original_pvc_name}"

            # 1. 先创建 StorageClass
            log.info(f"[HostPathPVC] Creating StorageClass for {original_pvc_name} ...")
            storage_class_name = self.hostpath_storage_class_manager.create_hostpath_storage_class(host_path,
                                                                                                   original_pvc_name)
            log.info(f"[HostPathPVC] StorageClass create result: {storage_class_name}")
            if not storage_class_name or not self._wait_for_storage_class(storage_class_name):
                log.error(f"[HostPathPVC] StorageClass {storage_class_name} not ready!")
                return None

            # 2. 再创建 PV
            log.info(f"[HostPathPVC] Creating PV for {original_pvc_name}, temp_pvc_name: {temp_pvc_name} ...")
            pv_name = self.hostpath_storage_class_manager.create_hostpath_pv(host_path, original_pvc_name,
                                                                             temp_pvc_name, self.namespace)
            log.info(f"[HostPathPVC] PV create result: {pv_name}")
            if not pv_name or not self._wait_for_pv(self.pv_api, pv_name):
                log.error(f"[HostPathPVC] PV {pv_name} not ready!")
                return None

            # 3. 创建临时 PVC
            log.info(f"[HostPathPVC] Creating temp PVC: {temp_pvc_name} ...")
            temp_pvc = {
                "apiVersion": "v1",
                "kind": "PersistentVolumeClaim",
                "metadata": {
                    "name": temp_pvc_name,
                    "namespace": self.namespace,
                    "labels": {
                        LabelConst.DPA_BACKUP_POD_COMMON_KEY: LabelConst.DPA_BACKUP_POD_COMMON_VALUE,
                        LabelConst.DPA_BACKUP_POD_TASK_KEY: self.task_id,
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name,
                        LabelConst.DPA_BACKUP_POD_PVC_KEY: original_pvc_name,
                        LabelConst.DPA_BACKUP_POD_PVC_SIZE_KEY: original_pvc.spec.resources.requests.get("storage",
                                                                                                         "1Gi")
                    },
                    "annotations": {
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name,
                        "dpa-hostpath": host_path
                    }
                },
                "spec": {
                    "accessModes": ["ReadOnlyMany"],  # 只读模式
                    "resources": {
                        "requests": {
                            "storage": original_pvc.spec.resources.requests.get("storage", "1Gi")
                        }
                    },
                    "storageClassName": f"{PREFIX.HOSTPATH_TEMP_PVC_PREFIX}-{self.task_id[-8:]}-{original_pvc_name}",
                    "volumeMode": "Filesystem"
                }
            }
            self.pvc_api.create(namespace=self.namespace, body=temp_pvc)
            log.info(f"[HostPathPVC] Temp PVC {temp_pvc_name} created, waiting for Bound ...")
            if not self._wait_for_pvc(self.pvc_api, self.namespace, temp_pvc_name):
                log.error(f"[HostPathPVC] PVC {temp_pvc_name} not bound!")
                return None
            log.info(f"Created readonly temp PVC: {temp_pvc_name} for hostpath: {host_path}")
            self.temp_pvc_list.append(temp_pvc_name)
            return temp_pvc_name
        except Exception as e:
            log.error(f"Failed to create readonly temp PVC for {original_pvc_name}: {e}")
            import traceback
            log.error(traceback.format_exc())
            return None

    def get_hostpath_pvcs(self, pvc_list: List[str]) -> Dict[str, str]:
        """
        获取 hostpath PVC 列表并创建临时 PVC
        :param pvc_list: PVC 名称列表
        :return: {原始 PVC 名称: 临时 PVC 名称} 的映射
        """
        hostpath_mapping = {}

        for pvc_name in pvc_list:
            is_hostpath, host_path = self.is_hostpath_pvc(pvc_name)
            if is_hostpath and host_path:
                temp_pvc_name = self.create_readonly_temp_pvc(pvc_name, host_path)
                if temp_pvc_name:
                    hostpath_mapping[pvc_name] = temp_pvc_name
                    log.info(f"Hostpath PVC mapping: {pvc_name} -> {temp_pvc_name}")

        return hostpath_mapping

    def cleanup_temp_pvcs(self):
        """清理创建的临时 PVC"""
        for temp_pvc_name in self.temp_pvc_list:
            try:
                self.pvc_api.delete(temp_pvc_name, self.namespace)
                log.info(f"Cleaned up temp PVC: {temp_pvc_name}")
            except Exception as e:
                log.warning(f"Failed to cleanup temp PVC {temp_pvc_name}: {e}")

        self.temp_pvc_list.clear()

    def get_temp_pvc_list(self) -> List[str]:
        """获取临时 PVC 列表"""
        return self.temp_pvc_list.copy()

        # 新增辅助方法：获取 hostPath 类型 PVC 绑定的节点

    def get_pvc_bound_node(self, pvc_name):
        """获取 hostPath 类型 PVC 绑定的节点（复用之前的节点解析逻辑）"""
        try:
            pvc = self.pvc_api.read(pvc_name, self.namespace)
            pv_name = pvc.spec.volume_name
            if not pv_name:
                return None

            pv = self.pv_api.read(pvc.spec.volume_name)
            # 解析 PV 的 nodeAffinity 配置（优先）
            if pv.spec.node_affinity and pv.spec.node_affinity.required:
                for term in pv.spec.node_affinity.required.node_selector_terms:
                    for expr in term.match_expressions:
                        if expr.key == "kubernetes.io/hostname" and expr.values:
                            return expr.values[0]

            # 若未配置 nodeAffinity，尝试从关联 Pod 推断（兼容不规范配置）
            log.warning(f"PV {pv_name} 未配置 nodeAffinity，尝试从关联 Pod 推断节点")
            pod_res = self.pod_api.list(self.namespace)
            for pod in pod_res.items:
                # 检查当前Pod是否引用目标PVC（整合原check_pod_uses_pvc逻辑）
                if pod.spec.volumes:  # 确保Pod定义了卷
                    for volume in pod.spec.volumes:
                        # 检查卷是否为PVC类型且名称匹配
                        if (volume.persistent_volume_claim and
                                volume.persistent_volume_claim.claim_name == pvc_name):

                            # 获取并返回节点名称
                            node_name = pod.spec.node_name
                            if node_name:
                                log.info(f"PVC {pvc_name} 找到绑定节点，所在节点：{node_name}")
                                return node_name
            log.warning(f"PVC {pvc_name} 未找到绑定节点")
            return None
        except Exception as e:
            log.error(f"获取 PVC {pvc_name} 绑定节点失败: {str(e)}")
            return None