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
        this.localStorageService = localStorageService;
        this.demoDbService = demoDbService;
        this.demoDBAgentProvider = demoDBAgentProvider;
        this.clusterBasicService = clusterBasicService;
        this.deployTypeService = deployTypeService;
    }

    @Override
    public boolean applicable(String object) {
        return ResourceSubTypeEnum.DEMO.getType().equals(object);
    }

    /**
     * 设置注册的agent信息到备份任务
     *
     * @param backupTask backupTask
     */
    @Override
    protected void supplyAgent(BackupTask backupTask) {
        // 获取环境ID
        String envId = backupTask.getProtectEnv().getUuid();
        ProtectedEnvironment protectedEnvironment = demoDbService.getEnvironmentById(envId);
        AgentSelectParam agentSelectParam = AgentSelectParam.builder()
            .resource(protectedEnvironment)
            .jobType(JobTypeEnum.BACKUP.getValue())
            .build();
        backupTask.setAgents(demoDBAgentProvider.getSelectedAgents(agentSelectParam));
    }

    /**
     * PM侧校验日志备份，并将校验结果设置到任务的额外参数中
     *
     * @param backupTask 通用备份框架备份参数对象
     */
    private void checkIsLogBackup(BackupTask backupTask) {
        log.info("Check Is LogBackup, TaskType: {}", backupTask.getBackupType());
        if (DemoDBConstant.LOG_BACKUP_TYPE.equals(backupTask.getBackupType())) {
            Map<String, String> advanceParams = backupTask.getAdvanceParams();
            advanceParams.put(DemoDBConstant.IS_CHECK_BACKUP_JOB_TYPE, "true");
        }
    }

    /**
     * 填充node信息
     *
     * @param backupTask backupTask
     */
    @Override
    protected void supplyNodes(BackupTask backupTask) {
        List<TaskEnvironment> taskEnvironments = demoDbService.supplyNodes(backupTask.getProtectEnv().getUuid());
        backupTask.getProtectEnv().setNodes(taskEnvironments);

        // 日志备份加上检查任务类型校验
        checkIsLogBackup(backupTask);
    }

    @Override
    public BackupTask supplyBackupTask(BackupTask backupTask) {
        if (!deployTypeService.isE1000()) {
            String currentClusterEsn = clusterBasicService.getCurrentClusterEsn();
            DemoDBClusterUtils.addRepositoryEsnAndRole(backupTask.getRepositories().get(0),
                currentClusterEsn);
            log.info("Set storage esn: {} to backup param", currentClusterEsn);
        }

        // 更新环境中的信息
        demoDbService.modifyBackupTaskParam(backupTask);
        return backupTask;
    }

    @Override
    public void finalize(PostBackupTask postBackupTask) {
        demoDbService.setNextBackupTypeWhenLogBackFail(postBackupTask);
    }
}
