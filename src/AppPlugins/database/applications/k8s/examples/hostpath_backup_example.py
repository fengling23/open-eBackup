#!/usr/bin/env python3
# -*- coding: utf-8 -*-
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

"""
HostPath PVC 备份功能使用示例

本示例展示如何使用新的 hostpath PVC 备份功能：
1. 检测 hostpath PVC
2. 创建只读的临时 PVC
3. 进行备份操作
4. 清理临时资源
"""

import sys
import os

# 添加项目路径
sys.path.append(os.path.join(os.path.dirname(__file__), '../../..'))

from k8s.common.hostpath_pvc_manager import HostPathPvcManager
from k8s.common.hostpath_storage_class_manager import HostPathStorageClassManager
from k8s.common.kubernetes_client.struct import ClusterAuthentication
from k8s.logger import log


def example_hostpath_backup():
    """HostPath PVC 备份示例"""
    
    # 1. 初始化认证信息（这里需要根据实际情况配置）
    cluster_auth = ClusterAuthentication(
        auth_type=1,  # Token 认证
        id="example-cluster"
    )
    # 设置 token 信息
    cluster_auth.token.address = "your-k8s-api-server"
    cluster_auth.token.port = "6443"
    cluster_auth.token.token_info = "your-token"
    cluster_auth.is_verify_ssl = "0"
    
    namespace = "default"
    task_id = "example-task-12345"
    
    # 2. 初始化 hostpath 管理器
    hostpath_pvc_manager = HostPathPvcManager(
        cluster_auth, namespace, task_id
    )
    
    hostpath_storage_class_manager = HostPathStorageClassManager(
        cluster_auth, task_id
    )
    
    # 3. 示例 PVC 列表（实际使用中会从 k8s 获取）
    pvc_list = ["example-hostpath-pvc", "example-csi-pvc"]
    
    try:
        # 4. 检测并处理 hostpath PVC
        log.info("开始检测 hostpath PVC...")
        hostpath_mapping = hostpath_pvc_manager.get_hostpath_pvcs(pvc_list)
        
        if hostpath_mapping:
            log.info(f"发现 hostpath PVC: {hostpath_mapping}")
            
            # 5. 为每个 hostpath PVC 创建 StorageClass
            for original_pvc, temp_pvc in hostpath_mapping.items():
                # 获取 hostpath 路径
                is_hostpath, host_path = hostpath_pvc_manager.is_hostpath_pvc(original_pvc)
                if is_hostpath and host_path:
                    # 创建 StorageClass
                    storage_class_name = hostpath_storage_class_manager.create_hostpath_storage_class(
                        host_path, original_pvc
                    )
                    if storage_class_name:
                        log.info(f"为 {original_pvc} 创建了 StorageClass: {storage_class_name}")
                        
                        # 创建 PV
                        pv_name = hostpath_storage_class_manager.create_hostpath_pv(
                            host_path, original_pvc, temp_pvc
                        )
                        if pv_name:
                            log.info(f"为 {original_pvc} 创建了 PV: {pv_name}")
        
        # 6. 模拟备份操作
        log.info("开始备份操作...")
        # 这里可以添加实际的备份逻辑
        
        # 7. 清理临时资源
        log.info("清理临时资源...")
        hostpath_pvc_manager.cleanup_temp_pvcs()
        hostpath_storage_class_manager.cleanup_storage_classes()
        
        log.info("HostPath PVC 备份示例完成")
        
    except Exception as e:
        log.error(f"HostPath PVC 备份示例失败: {e}")
        # 确保清理资源
        hostpath_pvc_manager.cleanup_temp_pvcs()
        hostpath_storage_class_manager.cleanup_storage_classes()
        raise


def test_hostpath_detection():
    """测试 hostpath PVC 检测功能"""
    
    # 模拟测试数据
    test_pvc_list = [
        "test-hostpath-pvc-1",
        "test-csi-pvc-1", 
        "test-hostpath-pvc-2"
    ]
    
    log.info("测试 hostpath PVC 检测功能...")
    log.info(f"测试 PVC 列表: {test_pvc_list}")
    
    # 这里可以添加具体的测试逻辑
    # 在实际环境中，需要真实的 k8s 集群和 hostpath PVC


if __name__ == "__main__":
    log.info("开始 HostPath PVC 备份功能测试...")
    
    try:
        # 运行示例
        example_hostpath_backup()
        
        # 运行测试
        test_hostpath_detection()
        
        log.info("所有测试完成")
        
    except Exception as e:
        log.error(f"测试失败: {e}")
        sys.exit(1) 