/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
package openbackup.database.base.plugin.utils;

import com.huawei.oceanprotect.copy.sdk.CopyEntityService;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.backup.v2.BackupTask;
import openbackup.data.protection.access.provider.sdk.base.Endpoint;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.enums.CopyFormatEnum;
import openbackup.data.protection.access.provider.sdk.enums.RestoreModeEnum;
import openbackup.data.protection.access.provider.sdk.lock.LockResourceBo;
import openbackup.data.protection.access.provider.sdk.lock.LockType;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.data.protection.access.provider.sdk.restore.v2.RestoreTask;
import openbackup.database.base.plugin.common.DatabaseConstants;
import openbackup.system.base.common.utils.json.JsonUtil;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.copy.model.CopyGeneratedByEnum;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

/**
 * 备份恢复任务工具类
 *
 */
@Slf4j
public final class ProtectionTaskUtils {
    private ProtectionTaskUtils() {
    }

    /**
     * 设置恢复模式
     *
     * @param restoreTask 恢复任务对象
     * @param copyEntityService 副本接口
     */
    public static void setRestoreMode(RestoreTask restoreTask, CopyEntityService copyEntityService) {
        Copy copy = copyEntityService.queryCopyByID(restoreTask.getCopyId());
        String generatedBy = copy.getGeneratedBy();
        if (CopyGeneratedByEnum.BY_CLOUD_ARCHIVE.value().equals(generatedBy)
            || CopyGeneratedByEnum.BY_TAPE_ARCHIVE.value().equals(generatedBy)) {
            restoreTask.setRestoreMode(RestoreModeEnum.DOWNLOAD_RESTORE.getMode());
        } else {
            restoreTask.setRestoreMode(RestoreModeEnum.LOCAL_RESTORE.getMode());
        }
        log.info("{} set restore mode success, target uuid: {}, copy id: {}, mode: {}, taskId: {}",
            copy.getResourceSubType(), restoreTask.getTargetObject().getUuid(), restoreTask.getCopyId(),
            restoreTask.getRestoreMode(), restoreTask.getTaskId());
    }

    /**
     * 原位置恢复被保护资源加锁
     *
     * @param task 恢复任务对象
     * @return 需要加锁的资源
     */
    public static List<LockResourceBo> getLockResources(RestoreTask task) {
        List<LockResourceBo> lockResourcesList = new ArrayList<>();
        lockResourcesList.add(new LockResourceBo(task.getTargetObject().getUuid(), LockType.WRITE));
        return lockResourcesList;
    }

    /**
     * 设置副本格式
     *
     * @param backupTask 备份对象
     */
    public static void setCopyFormat(BackupTask backupTask) {
        if (DatabaseConstants.LOG_BACKUP_TYPE.equals(backupTask.getBackupType())) {
            backupTask.setCopyFormat(CopyFormatEnum.INNER_DIRECTORY.getCopyFormat());
        } else {
            backupTask.setCopyFormat(CopyFormatEnum.INNER_SNAPSHOT.getCopyFormat());
        }
    }

    /**
     * 查询指定节点的受保护资源。
     *
     * @param resourceService 资源服务类。
     * @param endpoint 端点对象，包含IP和端口信息。
     * @return 返回与指定端点相关的任务环境列表。
     */
    public static List<TaskEnvironment> queryProtectedResources(ResourceService resourceService, Endpoint endpoint) {
        if (endpoint == null) {
            return Collections.emptyList();
        }
        // 构建查询条件
        Map<String, Object> conditions = new HashMap<>();
        conditions.put("endpoint", endpoint.getIp());
        conditions.put("port", endpoint.getPort());
        // 查询OP数据库库获取资源信息
        List<ProtectedResource> protectedResources = resourceService.queryAllResources(conditions);
        return protectedResources.stream().map(ProtectionTaskUtils::toTaskEnvironment).collect(Collectors.toList());
    }

    /**
     * 将ProtectedResource对象转换为TaskEnvironment对象。
     *
     * @param resource 需要转换的ProtectedResource对象。
     * @return 转换后的TaskEnvironment对象。
     */
    private static TaskEnvironment toTaskEnvironment(ProtectedResource resource) {
        // 使用JsonUtil将resource对象转换为JSON字符串，然后读取该字符串为TaskEnvironment对象
        TaskEnvironment environment = JsonUtil.read(JsonUtil.json(resource), TaskEnvironment.class);
        environment.setEndpoint(resource.getEndpoint());
        return environment;
    }
}