# HostPath PVC 备份功能指南

## 概述

本功能扩展了 k8s 备份项目，支持对 hostpath PVC 进行备份。由于 hostpath 没有 CSI 快照能力，我们通过创建只读的临时 PVC 指向同一路径来实现备份。

## 功能特点

- ✅ **自动检测**：自动检测 hostpath PVC
- ✅ **只读安全**：创建只读的临时 PVC，确保数据安全
- ✅ **统一处理**：与 CSI PVC 备份流程统一
- ✅ **自动清理**：备份完成后自动清理临时资源
- ✅ **错误处理**：完善的错误处理和回滚机制

## 工作原理

### 1. HostPath PVC 检测
```python
# 检测是否为 hostpath PVC
is_hostpath, host_path = hostpath_pvc_manager.is_hostpath_pvc(pvc_name)
```

### 2. 临时 PVC 创建
```python
# 为 hostpath PVC 创建只读的临时 PVC
temp_pvc_name = hostpath_pvc_manager.create_readonly_temp_pvc(original_pvc_name, host_path)
```

### 3. StorageClass 管理
```python
# 为 hostpath 创建临时 StorageClass
storage_class_name = hostpath_storage_class_manager.create_hostpath_storage_class(host_path, original_pvc_name)
```

## 使用方式

### 1. 基本使用

```python
from k8s.common.hostpath_pvc_manager import HostPathPvcManager
from k8s.common.hostpath_storage_class_manager import HostPathStorageClassManager

# 初始化管理器
hostpath_pvc_manager = HostPathPvcManager(cluster_auth, namespace, task_id)
hostpath_storage_class_manager = HostPathStorageClassManager(cluster_auth, task_id)

# 处理 hostpath PVC
pvc_list = ["pvc1", "pvc2", "pvc3"]
hostpath_mapping = hostpath_pvc_manager.get_hostpath_pvcs(pvc_list)

# 清理资源
hostpath_pvc_manager.cleanup_temp_pvcs()
hostpath_storage_class_manager.cleanup_storage_classes()
```

### 2. 集成到备份流程

在 `BackupTask` 中已经集成了 hostpath 处理：

```python
# 在 _get_pvc_by_labels 方法中自动处理
hostpath_mapping = self.hostpath_pvc_manager.get_hostpath_pvcs(pvc_list)

# 在 _create_snapshot_for_pvcs 方法中分离处理
hostpath_pvcs = []  # hostpath PVC 不需要快照
csi_pvcs = []       # CSI PVC 需要快照
```

## 配置要求

### 1. 权限要求

需要以下 RBAC 权限：

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata:
  name: dpa-hostpath-backup
rules:
- apiGroups: [""]
  resources: ["persistentvolumeclaims", "persistentvolumes"]
  verbs: ["get", "list", "create", "delete"]
- apiGroups: ["storage.k8s.io"]
  resources: ["storageclasses"]
  verbs: ["get", "list", "create", "delete"]
```

### 2. 命名空间要求

- 临时 PVC 和 PV 会在目标命名空间中创建
- 需要确保命名空间有足够的资源配额

## 资源命名规则

### 1. 临时 PVC 命名
```
{dpa-hostpath-temp}-{task_id后8位}-{原始PVC名称}
```

### 2. StorageClass 命名
```
{dpa-hostpath-temp}-{task_id后8位}-{原始PVC名称}
```

### 3. PV 命名
```
{dpa-hostpath-temp}-{task_id后8位}-{原始PVC名称}-pv
```

## 标签和注解

### 1. 标签
- `dpa-backup-hostpath: "true"`：标识为 hostpath 备份
- `dpa-original-pvc: {原始PVC名称}`：原始 PVC 名称
- `dpa-backup-pod-task: {task_id}`：任务 ID

### 2. 注解
- `dpa-backup-hostpath: "true"`：标识为 hostpath 备份
- `dpa-original-pvc: {原始PVC名称}`：原始 PVC 名称
- `dpa-hostpath: {hostpath路径}`：hostpath 路径

## 错误处理

### 1. 常见错误

1. **权限不足**
   ```
   Error: Forbidden - 需要 PVC 和 StorageClass 的创建权限
   ```

2. **hostpath 路径不存在**
   ```
   Error: hostpath path not found - 检查 hostpath 路径是否存在
   ```

3. **临时 PVC 创建失败**
   ```
   Error: Failed to create temp PVC - 检查命名空间资源配额
   ```

### 2. 回滚机制

如果备份过程中出现错误，系统会自动清理临时资源：

```python
try:
    # 备份操作
    backup_operation()
except Exception as e:
    # 自动清理
    hostpath_pvc_manager.cleanup_temp_pvcs()
    hostpath_storage_class_manager.cleanup_storage_classes()
    raise
```

## 监控和日志

### 1. 关键日志

- `Found hostpath PVC: {pvc_name}, path: {host_path}`
- `Created readonly temp PVC: {temp_pvc_name} for hostpath: {host_path}`
- `Hostpath PVCs (no snapshot needed): {hostpath_pvcs}`
- `Cleaned up temp PVC: {temp_pvc_name}`

### 2. 监控指标

- hostpath PVC 检测数量
- 临时 PVC 创建成功率
- 备份完成时间
- 资源清理状态

## 最佳实践

### 1. 性能优化

- 批量处理 hostpath PVC
- 并行创建临时资源
- 及时清理临时资源

### 2. 安全考虑

- 只读模式确保数据安全
- 临时资源自动清理
- 权限最小化原则

### 3. 故障恢复

- 定期检查临时资源清理状态
- 监控备份任务完成情况
- 建立故障恢复流程

## 限制和注意事项

### 1. 限制

- 只支持 hostpath 类型的 PVC
- 临时 PVC 为只读模式
- 需要足够的命名空间资源配额

### 2. 注意事项

- 确保 hostpath 路径存在且可访问
- 监控临时资源的创建和清理
- 定期检查备份任务的完成状态

## 故障排除

### 1. 检查 hostpath PVC

```bash
# 检查 PVC 类型
kubectl get pvc <pvc-name> -o yaml

# 检查对应的 PV
kubectl get pv <pv-name> -o yaml
```

### 2. 检查临时资源

```bash
# 检查临时 PVC
kubectl get pvc -l dpa-backup-hostpath=true

# 检查临时 StorageClass
kubectl get storageclass -l dpa-backup-hostpath=true
```

### 3. 手动清理

```bash
# 清理临时 PVC
kubectl delete pvc -l dpa-backup-hostpath=true

# 清理临时 StorageClass
kubectl delete storageclass -l dpa-backup-hostpath=true
```

## 版本历史

- **v1.0.0**: 初始版本，支持基本的 hostpath PVC 备份功能
- **v1.1.0**: 添加自动清理和错误处理
- **v1.2.0**: 优化性能和安全性 