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

from typing import Dict, Optional

from k8s.common.kubernetes_client.k8s_api_class_storage.k8s_storage_class_api import \
    ResourceStorageClass
from k8s.common.kubernetes_client.struct import ClusterAuthentication
from k8s.common.const import PREFIX
from k8s.common.label_const import LabelConst
from k8s.logger import log


class HostPathStorageClassManager:
    """HostPath StorageClass 管理器，用于创建和管理 hostpath 的临时 StorageClass"""
    
    def __init__(self, cluster_authentication: ClusterAuthentication, task_id: str):
        self.cluster_authentication = cluster_authentication
        self.task_id = task_id
        self.storage_class_api = ResourceStorageClass(cluster_authentication)
        self.created_storage_classes = []  # 存储创建的 StorageClass 名称
    
    def create_hostpath_storage_class(self, host_path: str, original_pvc_name: str) -> Optional[str]:
        """
        为 hostpath 创建临时 StorageClass
        :param host_path: hostpath 路径
        :param original_pvc_name: 原始 PVC 名称
        :return: StorageClass 名称
        """
        try:
            # 创建 StorageClass 名称
            storage_class_name = f"{PREFIX.HOSTPATH_TEMP_PVC_PREFIX}-{self.task_id[-8:]}-{original_pvc_name}"
            
            # 创建 StorageClass 的 YAML 定义
            storage_class = {
                "apiVersion": "storage.k8s.io/v1",
                "kind": "StorageClass",
                "metadata": {
                    "name": storage_class_name,
                    "labels": {
                        LabelConst.DPA_BACKUP_POD_COMMON_KEY: LabelConst.DPA_BACKUP_POD_COMMON_VALUE,
                        LabelConst.DPA_BACKUP_POD_TASK_KEY: self.task_id,
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name
                    },
                    "annotations": {
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name,
                        "dpa-hostpath": host_path
                    }
                },
                "provisioner": "kubernetes.io/no-provisioner",  # 不自动供应
                "volumeBindingMode": "Immediate",
                "allowVolumeExpansion": False,
                "parameters": {
                    "type": "hostpath",
                    "path": host_path
                }
            }
            
            # 创建 StorageClass
            self.storage_class_api.create(storage_class)
            log.info(f"Created hostpath StorageClass: {storage_class_name} for path: {host_path}")
            
            self.created_storage_classes.append(storage_class_name)
            return storage_class_name
            
        except Exception as e:
            log.error(f"Failed to create hostpath StorageClass for {original_pvc_name}: {e}")
            return None
    
    def create_hostpath_pv(self, host_path: str, original_pvc_name: str, temp_pvc_name: str, pvc_namespace: str) -> Optional[str]:
        """
        为 hostpath 创建临时 PV
        :param host_path: hostpath 路径
        :param original_pvc_name: 原始 PVC 名称
        :param temp_pvc_name: 临时 PVC 名称
        :return: PV 名称
        """
        try:
            from k8s.common.kubernetes_client.k8s_api_class_core.k8s_persistent_volume_api import \
                ResourcePersistentVolume
            
            pv_api = ResourcePersistentVolume(self.cluster_authentication)
            
            # 创建 PV 名称
            pv_name = f"{PREFIX.HOSTPATH_TEMP_PVC_PREFIX}-{self.task_id[-8:]}-{original_pvc_name}-pv"
            
            # 创建 PV 的 YAML 定义
            persistent_volume = {
                "apiVersion": "v1",
                "kind": "PersistentVolume",
                "metadata": {
                    "name": pv_name,
                    "labels": {
                        LabelConst.DPA_BACKUP_POD_COMMON_KEY: LabelConst.DPA_BACKUP_POD_COMMON_VALUE,
                        LabelConst.DPA_BACKUP_POD_TASK_KEY: self.task_id,
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name
                    },
                    "annotations": {
                        "dpa-backup-hostpath": "true",
                        "dpa-original-pvc": original_pvc_name,
                        "dpa-hostpath": host_path
                    }
                },
                "spec": {
                    "capacity": {
                        "storage": "1Gi"  # 默认大小，实际使用时会根据 PVC 调整
                    },
                    "accessModes": ["ReadOnlyMany"],  # 只读模式
                    "persistentVolumeReclaimPolicy": "Delete",
                    "storageClassName": f"{PREFIX.HOSTPATH_TEMP_PVC_PREFIX}-{self.task_id[-8:]}-{original_pvc_name}",
                    "hostPath": {
                        "path": host_path,
                        "type": "DirectoryOrCreate"
                    },
                    "claimRef": {
                        "apiVersion": "v1",
                        "kind": "PersistentVolumeClaim",
                        "name": temp_pvc_name,
                        "namespace": pvc_namespace  # 修正为实际 PVC 命名空间
                    }
                }
            }
            
            # 先创建 PV，再创建 PVC
            pv_api.create(persistent_volume)
            log.info(f"Created hostpath PV: {pv_name} for path: {host_path}")
            
            return pv_name
            
        except Exception as e:
            log.error(f"Failed to create hostpath PV for {original_pvc_name}: {e}")
            return None
    
    def cleanup_storage_classes(self):
        """清理创建的 StorageClass"""
        for storage_class_name in self.created_storage_classes:
            try:
                self.storage_class_api.delete(storage_class_name)
                log.info(f"Cleaned up StorageClass: {storage_class_name}")
            except Exception as e:
                log.warning(f"Failed to cleanup StorageClass {storage_class_name}: {e}")
        
        self.created_storage_classes.clear()
    
    def get_created_storage_classes(self) -> list:
        """获取创建的 StorageClass 列表"""
        return self.created_storage_classes.copy() 