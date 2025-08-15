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
import openbackup.data.protection.access.provider.sdk.agent.AgentSelectParam;
import openbackup.data.protection.access.provider.sdk.backup.v2.BackupTask;
import openbackup.data.protection.access.provider.sdk.backup.v2.PostBackupTask;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.database.base.plugin.interceptor.AbstractDbBackupInterceptor;
import openbackup.demodb.protection.access.constant.DemoDBConstant;
import openbackup.demodb.protection.access.provider.DemoDBAgentProvider;
import openbackup.demodb.protection.access.service.DemoDBService;
import openbackup.demodb.protection.access.util.DemoDBClusterUtils;
import openbackup.system.base.sdk.job.model.JobTypeEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.service.DeployTypeService;

import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Map;

/**
 * DemoDb环境注册提供者
 *
 */

@Component
@Slf4j
public class DemoDBBackupInterceptor extends AbstractDbBackupInterceptor {
    private final LocalStorageService localStorageService;

    private final DemoDBService demoDbService;

    private final DemoDBAgentProvider demoDBAgentProvider;

    private final ClusterBasicService clusterBasicService;

    private final DeployTypeService deployTypeService;

    /**
     * 构造器
     *
     * @param localStorageService localStorageService
     * @param demoDbService demoDBService
     * @param demoDBAgentProvider demoDBAgentProvider
     * @param clusterBasicService clusterBasicService
     * @param deployTypeService deployTypeService
     */
    public DemoDBBackupInterceptor(LocalStorageService localStorageService, DemoDBService demoDbService,
        DemoDBAgentProvider demoDBAgentProvider, ClusterBasicService clusterBasicService,
        DeployTypeService deployTypeService) {
        log.info("start to demo backup.");
    }

    @Override
    public boolean applicable(String object) {
        return ResourceSubTypeEnum.DEMO.getType().equals(object);
    }

    @Override
    public BackupTask supplyBackupTask(BackupTask backupTask) {
        return backupTask;
    }
}
