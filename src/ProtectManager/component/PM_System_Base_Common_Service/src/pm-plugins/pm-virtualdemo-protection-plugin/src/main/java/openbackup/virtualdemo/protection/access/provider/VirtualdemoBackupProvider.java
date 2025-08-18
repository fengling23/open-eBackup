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
package openbackup.virtualdemo.protection.access.provider;

import lombok.extern.slf4j.Slf4j;
import openbackup.cnware.protection.access.service.CnwareCommonService;
import openbackup.data.protection.access.provider.sdk.backup.v2.BackupInterceptorProvider;
import openbackup.data.protection.access.provider.sdk.backup.v2.BackupTask;
import openbackup.data.protection.access.provider.sdk.base.v2.StorageRepository;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.data.protection.access.provider.sdk.enums.CopyFormatEnum;
import openbackup.data.protection.access.provider.sdk.enums.RepositoryTypeEnum;
import openbackup.data.protection.access.provider.sdk.enums.SpeedStatisticsEnum;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.data.protection.access.provider.sdk.util.TaskUtil;
import openbackup.system.base.common.constants.IsmNumberConstant;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.util.BeanTools;

import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Map;

/**
 * CNware 备份Provider
 *
 */
@Component
@Slf4j
public class VirtualdemoBackupProvider implements BackupInterceptorProvider {
    /**
     * 构造器注入
     *
     * @param resourceService resourceService
     * @param cnwareCommonService cnwareCommonService
     */
    public VirtualdemoBackupProvider(ResourceService resourceService, CnwareCommonService cnwareCommonService) {
    }

    /**
     * 应用备份拦截器，对备份请求进行拦截，对备份参数信息修改或扩展
     *
     * @param backupTask 备份任务参数对象{@link BackupTask}
     * @return 返回备份任务backupTask参数
     */
    @Override
    public BackupTask initialize(BackupTask backupTask) {
        log.info("Start cnware backup, Backup taskId: {}", backupTask.getTaskId());
        return backupTask;
    }

    /**
     * detect object applicable
     *
     * @param subType subType
     * @return detect result
     */
    @Override
    public boolean applicable(String subType) {
        return ResourceSubTypeEnum.VIRTUAL_DEMO.equalsSubType(subType);
    }
}
