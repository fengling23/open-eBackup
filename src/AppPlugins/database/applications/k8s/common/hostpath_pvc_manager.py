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

import time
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
    """HostPath PVC 管理器 - 优化版，使用静态 PV 配置，无需 StorageClass"""

    def __init__(self, cluster_authentication: ClusterAuthentication, namespace: str, task_id: str):
        self.cluster_authentication = cluster_authentication
        self.namespace = namespace
        self.task_id = task_id
        self.pvc_api = ResourcePersistentVolumeClaim(cluster_authentication)
        self.pv_api = ResourcePersistentVolume(cluster_authentication)
        self.pod_api = ResourcePod(cluster_authentication)
        self.temp_pvc_list = []  # 存储创建的临时 PVC 名称
        self.created_pvs = []    # 存储创建的 PV 名称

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

    def _wait_for_pvc_bound(self, pvc_name: str, timeout: int = 15) -> bool:
        """等待 PVC 绑定"""
        for _ in range(timeout):
            try:
                pvc = self.pvc_api.read(pvc_name, self.namespace)
                if pvc and getattr(pvc.status, 'phase', None) == 'Bound':
                    return True
            except Exception:
                pass
            time.sleep(1)
        return False

    def _create_static_hostpath_pv(self, host_path: str, pvc_name: str, 
                                  access_modes: List[str], capacity: str = "1Gi") -> Optional[str]:
        """
        创建静态 HostPath PV
        
        :param host_path: HostPath 路径
        :param pvc_name: 关联的 PVC 名称
        :param access_modes: 访问模式，如 ["ReadOnlyMany"] 或 ["ReadWriteOnce"]
        :param capacity: 存储容量
        :return: 创建的 PV 名称
        """
        try:
            pv_name = f"dpa-hostpath-{self.task_id[-8:]}-{pvc_name}"
            
            log.info(f"[HostPathPVC] Creating static PV: {pv_name}")
            
            # 构建静态 PV 定义
            pv_spec = {
                "apiVersion": "v1",
                "kind": "PersistentVolume",
                "metadata": {
                    "name": pv_name,
                    "labels": {
                        LabelConst.DPA_BACKUP_POD_COMMON_KEY: LabelConst.DPA_BACKUP_POD_COMMON_VALUE,
                        LabelConst.DPA_BACKUP_POD_TASK_KEY: self.task_id,
                        "dpa-backup-hostpath": "true",
                        "dpa-pvc-name": pvc_name
                    },
                    "annotations": {
                        "dpa-backup-hostpath": "true",
                        "dpa-hostpath": host_path,
                        "dpa-target-pvc": pvc_name
                    }
                },
                "spec": {
                    "capacity": {"storage": capacity},
                    "accessModes": access_modes,
                    "persistentVolumeReclaimPolicy": "Delete",
                    # 关键：不设置 storageClassName，使用静态绑定
                    "hostPath": {
                        "path": host_path,
                        "type": "DirectoryOrCreate"
                    },
                    # 预设置 claimRef 用于静态绑定
                    "claimRef": {
                        "apiVersion": "v1",
                        "kind": "PersistentVolumeClaim",
                        "name": pvc_name,
                        "namespace": self.namespace
                    }
                }
            }
            
            # 创建 PV
            self.pv_api.create(pv_spec)
            
            # 等待 PV 可用
            if self._wait_for_pv_available(pv_name):
                log.info(f"[HostPathPVC] Successfully created static PV: {pv_name}")
                self.created_pvs.append(pv_name)
                return pv_name
            else:
                log.error(f"[HostPathPVC] PV {pv_name} not available after creation")
                return None
                
        except Exception as e:
            log.error(f"[HostPathPVC] Failed to create static PV for {pvc_name}: {e}")
            import traceback
            log.error(traceback.format_exc())
            return None

    def create_readonly_temp_pvc(self, original_pvc_name: str, host_path: str) -> Optional[str]:
        """
        为 hostpath PVC 创建只读的临时 PVC（使用静态 PV 配置）
        
        :param original_pvc_name: 原始 PVC 名称
        :param host_path: hostpath 路径
        :return: 临时 PVC 名称
        """
        try:
            log.info(f"[HostPathPVC] Creating readonly temp PVC for {original_pvc_name}")
            
            # 获取原始 PVC 信息
            original_pvc = self.pvc_api.read(original_pvc_name, self.namespace)
            capacity = original_pvc.spec.resources.requests.get("storage", "1Gi")
            
            # 生成临时 PVC 名称
            temp_pvc_name = f"{PREFIX.HOSTPATH_TEMP_PVC_PREFIX}-{self.task_id[-8:]}-{original_pvc_name}"
            
            # 1. 创建静态 PV（只读模式）
            pv_name = self._create_static_hostpath_pv(
                host_path=host_path,
                pvc_name=temp_pvc_name,
                access_modes=["ReadOnlyMany"],
                capacity=capacity
            )
            
            if not pv_name:
                log.error(f"[HostPathPVC] Failed to create static PV for {original_pvc_name}")
                return None
            
            # 2. 创建临时 PVC（静态绑定，无需 storageClassName）
            temp_pvc_spec = {
                "apiVersion": "v1",
                "kind": "PersistentVolumeClaim",
                "metadata": {
                    "name": temp_pvc_name,
                    "namespace": self.namespace,
                    "labels": {
                        # 系统必需标签
                        LabelConst.DPA_BACKUP_POD_COMMON_KEY: LabelConst.DPA_BACKUP_POD_COMMON_VALUE,
                        LabelConst.DPA_BACKUP_POD_TASK_KEY: self.task_id,
                        LabelConst.DPA_BACKUP_POD_PVC_KEY: original_pvc_name,
                        LabelConst.DPA_BACKUP_POD_PVC_SIZE_KEY: capacity,
                        # 扩展标签
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name
                    },
                    "annotations": {
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name,
                        "dpa-hostpath": host_path,
                        "dpa-static-pv": pv_name
                    }
                },
                "spec": {
                    "accessModes": ["ReadOnlyMany"],
                    "resources": {"requests": {"storage": capacity}},
                    "volumeMode": "Filesystem",
                    "volumeName": pv_name  # 关键：直接指定 PV 名称进行静态绑定
                    # 不设置 storageClassName，使用默认静态绑定行为
                }
            }
            
            # 创建 PVC
            self.pvc_api.create(namespace=self.namespace, body=temp_pvc_spec)
            
            # 等待 PVC 绑定
            if self._wait_for_pvc_bound(temp_pvc_name):
                log.info(f"[HostPathPVC] Successfully created readonly temp PVC: {temp_pvc_name}")
                self.temp_pvc_list.append(temp_pvc_name)
                return temp_pvc_name
            else:
                log.error(f"[HostPathPVC] PVC {temp_pvc_name} not bound")
                return None
                
        except Exception as e:
            log.error(f"[HostPathPVC] Failed to create readonly temp PVC for {original_pvc_name}: {e}")
            import traceback
            log.error(traceback.format_exc())
            return None

    def create_writable_temp_pvc_for_restore(self, target_pvc_name: str, host_path: str, capacity: str) -> Optional[str]:
        """
        为恢复创建可写临时 PVC（使用静态 PV 配置）
        
        :param target_pvc_name: 目标 PVC 名称
        :param host_path: hostpath 路径
        :param capacity: 存储容量
        :return: 临时 PVC 名称
        """
        try:
            log.info(f"[HostPathPVC] Creating writable temp PVC for restore: {target_pvc_name}")
            
            # 生成临时 PVC 名称
            temp_pvc_name = f"{PREFIX.HOSTPATH_TEMP_PVC_PREFIX}-restore-{self.task_id[-8:]}-{target_pvc_name}"
            
            # 1. 创建静态 PV（可写模式）
            pv_name = self._create_static_hostpath_pv(
                host_path=host_path,
                pvc_name=temp_pvc_name,
                access_modes=["ReadWriteOnce"],
                capacity=capacity
            )
            
            if not pv_name:
                log.error(f"[HostPathPVC] Failed to create static PV for restore: {target_pvc_name}")
                return None
            
            # 2. 创建临时 PVC（静态绑定）
            temp_pvc_spec = {
                "apiVersion": "v1",
                "kind": "PersistentVolumeClaim",
                "metadata": {
                    "name": temp_pvc_name,
                    "namespace": self.namespace,
                    "labels": {
                        # 系统必需标签
                        LabelConst.DPA_BACKUP_POD_COMMON_KEY: LabelConst.DPA_BACKUP_POD_COMMON_VALUE,
                        LabelConst.DPA_BACKUP_POD_TASK_KEY: self.task_id,
                        LabelConst.DPA_BACKUP_POD_PVC_KEY: target_pvc_name,
                        LabelConst.DPA_BACKUP_POD_PVC_SIZE_KEY: capacity,
                        # 扩展标签
                        "dpa-restore-hostpath": "true",
                        "dpa-target-pvc": target_pvc_name
                    },
                    "annotations": {
                        "dpa-restore-hostpath": "true",
                        "dpa-target-pvc": target_pvc_name,
                        "dpa-hostpath": host_path,
                        "dpa-static-pv": pv_name
                    }
                },
                "spec": {
                    "accessModes": ["ReadWriteOnce"],
                    "resources": {"requests": {"storage": capacity}},
                    "volumeMode": "Filesystem",
                    "volumeName": pv_name  # 关键：直接指定 PV 名称进行静态绑定
                }
            }
            
            # 创建 PVC
            self.pvc_api.create(namespace=self.namespace, body=temp_pvc_spec)
            
            # 等待 PVC 绑定
            if self._wait_for_pvc_bound(temp_pvc_name):
                log.info(f"[HostPathPVC] Successfully created writable temp PVC: {temp_pvc_name}")
                self.temp_pvc_list.append(temp_pvc_name)
                return temp_pvc_name
            else:
                log.error(f"[HostPathPVC] PVC {temp_pvc_name} not bound")
                return None
                
        except Exception as e:
            log.error(f"[HostPathPVC] Failed to create writable temp PVC for {target_pvc_name}: {e}")
            import traceback
            log.error(traceback.format_exc())
            return None

    def get_hostpath_pvcs(self, pvc_list: List[str]) -> Dict[str, str]:
        """
        获取 hostpath PVC 列表并创建备份临时 PVC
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
                    log.info(f"[HostPathPVC] HostPath PVC mapping: {pvc_name} -> {temp_pvc_name}")

        return hostpath_mapping

    def cleanup_temp_pvcs(self):
        """清理创建的临时 PVC 和静态 PV"""
        # 清理临时 PVC
        for temp_pvc_name in self.temp_pvc_list:
            try:
                # 检查 PVC 是否还存在，避免重复删除
                try:
                    self.pvc_api.read(temp_pvc_name, self.namespace)
                except Exception:
                    # PVC 不存在，跳过删除
                    log.debug(f"[HostPathPVC] PVC {temp_pvc_name} already deleted, skipping")
                    continue
                
                self.pvc_api.delete(temp_pvc_name, self.namespace)
                log.info(f"[HostPathPVC] Cleaned up temp PVC: {temp_pvc_name}")
            except Exception as e:
                log.warning(f"[HostPathPVC] Failed to cleanup temp PVC {temp_pvc_name}: {e}")

        # 清理创建的静态 PV
        for pv_name in self.created_pvs:
            try:
                # 检查 PV 是否还存在，避免重复删除
                try:
                    self.pv_api.read(pv_name)
                except Exception:
                    # PV 不存在，跳过删除
                    log.debug(f"[HostPathPVC] PV {pv_name} already deleted, skipping")
                    continue
                
                self.pv_api.delete(pv_name)
                log.info(f"[HostPathPVC] Cleaned up static PV: {pv_name}")
            except Exception as e:
                log.warning(f"[HostPathPVC] Failed to cleanup PV {pv_name}: {e}")

        # 基于标签的后备清理（确保没有遗漏）
        self._cleanup_by_labels()

        self.temp_pvc_list.clear()
        self.created_pvs.clear()

    def _cleanup_by_labels(self):
        """基于标签清理遗留的 HostPath 资源（后备机制）"""
        try:
            # 清理遗留的 HostPath 临时 PVC
            label_selector = f"{LabelConst.DPA_BACKUP_POD_TASK_KEY}={self.task_id},dpa-backup-hostpath=true"
            pvc_list = self.pvc_api.list(self.namespace, label_selector=label_selector)
            
            for pvc in pvc_list.items:
                pvc_name = pvc.metadata.name
                if PREFIX.HOSTPATH_TEMP_PVC_PREFIX in pvc_name and pvc_name not in self.temp_pvc_list:
                    try:
                        # 检查 PVC 是否还存在，避免重复删除
                        try:
                            self.pvc_api.read(pvc_name, self.namespace)
                        except Exception:
                            # PVC 不存在，跳过删除
                            log.debug(f"[HostPathPVC] Fallback PVC {pvc_name} already deleted, skipping")
                            continue
                        
                        self.pvc_api.delete(pvc_name, self.namespace)
                        log.info(f"[HostPathPVC] Fallback cleanup temp PVC: {pvc_name}")
                    except Exception as e:
                        log.warning(f"[HostPathPVC] Fallback cleanup PVC {pvc_name} failed: {e}")
                        
            # 清理遗留的 HostPath 静态 PV
            pv_label_selector = f"{LabelConst.DPA_BACKUP_POD_TASK_KEY}={self.task_id},dpa-backup-hostpath=true"
            pv_list = self.pv_api.list(label_selector=pv_label_selector)
            
            for pv in pv_list.items:
                pv_name = pv.metadata.name
                if pv_name not in self.created_pvs:
                    try:
                        # 检查 PV 是否还存在，避免重复删除
                        try:
                            self.pv_api.read(pv_name)
                        except Exception:
                            # PV 不存在，跳过删除
                            log.debug(f"[HostPathPVC] Fallback PV {pv_name} already deleted, skipping")
                            continue
                        
                        self.pv_api.delete(pv_name)
                        log.info(f"[HostPathPVC] Fallback cleanup static PV: {pv_name}")
                    except Exception as e:
                        log.warning(f"[HostPathPVC] Fallback cleanup PV {pv_name} failed: {e}")
                        
        except Exception as e:
            log.warning(f"[HostPathPVC] Label-based cleanup failed: {e}")

    def get_temp_pvc_list(self) -> List[str]:
        """获取临时 PVC 列表"""
        return self.temp_pvc_list.copy()

    def get_pvc_bound_node(self, pvc_name):
        """获取 hostPath 类型 PVC 绑定的节点"""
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

            # 若未配置 nodeAffinity，尝试从关联 Pod 推断
            log.warning(f"[HostPathPVC] PV {pv_name} 未配置 nodeAffinity，尝试从关联 Pod 推断节点")
            pod_res = self.pod_api.list(self.namespace)
            for pod in pod_res.items:
                if pod.spec.volumes:
                    for volume in pod.spec.volumes:
                        if (volume.persistent_volume_claim and
                                volume.persistent_volume_claim.claim_name == pvc_name):
                            node_name = pod.spec.node_name
                            if node_name:
                                log.info(f"[HostPathPVC] PVC {pvc_name} 找到绑定节点：{node_name}")
                                return node_name
            
            log.warning(f"[HostPathPVC] PVC {pvc_name} 未找到绑定节点")
            return None
            
        except Exception as e:
            log.error(f"[HostPathPVC] 获取 PVC {pvc_name} 绑定节点失败: {str(e)}")
            return None

    # ===== 优化：统一的 nodeAffinity 处理工具 =====
    def has_pv_node_affinity(self, pv_obj) -> bool:
        try:
            spec = getattr(pv_obj, 'spec', None)
            node_affinity = getattr(spec, 'node_affinity', None)
            if node_affinity and getattr(node_affinity, 'required', None):
                for term in (node_affinity.required.node_selector_terms or []):
                    for expr in (term.match_expressions or []):
                        if expr.key == 'kubernetes.io/hostname' and getattr(expr, 'values', None):
                            return True
            return False
        except Exception:
            return False

    def ensure_pv_node_affinity(self, pv_name: str, node_name: str) -> bool:
        """若为hostPath PV且未设置nodeAffinity，则为其设置指定节点亲和。"""
        try:
            pv_obj = self.pv_api.read(pv_name)
            spec = getattr(pv_obj, 'spec', None)
            if not spec or not getattr(spec, 'host_path', None):
                return False
            if self.has_pv_node_affinity(pv_obj):
                return True
            patch_body = {
                "spec": {
                    "nodeAffinity": {
                        "required": {
                            "nodeSelectorTerms": [
                                {
                                    "matchExpressions": [
                                        {"key": "kubernetes.io/hostname", "operator": "In", "values": [node_name]}
                                    ]
                                }
                            ]
                        }
                    }
                }
            }
            self.pv_api.patch(pv_name, patch_body)
            # verify
            pv_after = self.pv_api.read(pv_name)
            return self.has_pv_node_affinity(pv_after)
        except Exception as e:
            log.warning(f"[HostPathPVC] ensure_pv_node_affinity failed: pv={pv_name}, node={node_name}, err={e}")
            return False

    def ensure_pvc_pv_affinity(self, pvc_name: str, node_name: str) -> bool:
        """根据 PVC 找到 PV 并打 nodeAffinity。"""
        try:
            pvc = self.pvc_api.read(pvc_name, self.namespace)
            pv_name = getattr(getattr(pvc, 'spec', None), 'volume_name', None)
            if not pv_name:
                log.info(f"[HostPathPVC] PVC has no bound PV yet, skip ensure affinity: pvc={pvc_name}")
                return False
            return self.ensure_pv_node_affinity(pv_name, node_name)
        except Exception as e:
            log.warning(f"[HostPathPVC] ensure_pvc_pv_affinity failed: pvc={pvc_name}, node={node_name}, err={e}")
            return False