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
package openbackup.demodb.protection.access.interceptor;

import com.huawei.oceanprotect.base.cluster.sdk.service.ClusterBasicService;
import com.huawei.oceanprotect.repository.service.LocalStorageService;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.backup.v2.BackupTask;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.service.DeployTypeService;
import openbackup.database.base.plugin.interceptor.AbstractDbBackupInterceptor;
import openbackup.database.base.plugin.enums.DatabaseDeployTypeEnum;
import org.springframework.stereotype.Component;
import openbackup.system.base.common.utils.json.JsonUtil;

/**
 * DemoDb环境注册提供者
 *
 */

@Component
@Slf4j
public class DemoDBBackupInterceptor extends AbstractDbBackupInterceptor {
    private final LocalStorageService localStorageService;

    private final ClusterBasicService clusterBasicService;

    private final DeployTypeService deployTypeService;

    /**
     * 构造器
     *
     * @param localStorageService localStorageService
     * @param clusterBasicService clusterBasicService
     * @param deployTypeService deployTypeService
     */
    public DemoDBBackupInterceptor(LocalStorageService localStorageService, ClusterBasicService clusterBasicService,
                                   DeployTypeService deployTypeService) {
        this.localStorageService = localStorageService;
        this.clusterBasicService = clusterBasicService;
        this.deployTypeService = deployTypeService;
        log.info("start to demo backup.");
    }

    @Override
    public boolean applicable(String object) {
        return ResourceSubTypeEnum.DEMODB.getType().equals(object);
    }

    @Override
    public BackupTask supplyBackupTask(BackupTask backupTask) {
        Map<String, String> envExtendInfo = backupTask.getProtectEnv().getExtendInfo();
        envExtendInfo.put("deployType", DatabaseDeployTypeEnum.SINGLE.getType());
        log.info("================== GOT supplyBackupTask END======================{}=", JsonUtil.json(backupTask));
        return backupTask;
    }
}