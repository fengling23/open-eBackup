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

import com.huawei.oceanprotect.kms.sdk.EncryptorService;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.access.framework.core.common.util.EnvironmentLinkStatusHelper;
import openbackup.data.protection.access.provider.sdk.agent.AgentSelectParam;
import openbackup.data.protection.access.provider.sdk.base.Endpoint;
import openbackup.data.protection.access.provider.sdk.base.v2.StorageRepository;
import openbackup.data.protection.access.provider.sdk.enums.RestoreModeEnum;
import openbackup.data.protection.access.provider.sdk.enums.SpeedStatisticsEnum;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironmentService;
import openbackup.data.protection.access.provider.sdk.restore.v2.RestoreTask;
import openbackup.database.base.plugin.common.DatabaseConstants;
import openbackup.database.base.plugin.enums.DatabaseDeployTypeEnum;
import openbackup.database.base.plugin.interceptor.AbstractDbRestoreInterceptorProvider;
import openbackup.demodb.protection.access.constant.DemoDBConstant;
import openbackup.demodb.protection.access.provider.DemoDBAgentProvider;
import openbackup.demodb.protection.access.service.DemoDBService;
import openbackup.demodb.protection.access.util.DemoDBClusterUtils;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.sdk.cluster.api.ClusterNativeApi;
import openbackup.system.base.sdk.copy.CopyRestApi;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.copy.model.CopyGeneratedByEnum;
import openbackup.system.base.sdk.job.model.JobTypeEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.util.BeanTools;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

/**
 * DemoDb 恢复任务基础数据Provider
 *
 */
@Slf4j
@Component
public class DemoDBRestoreInterceptor extends AbstractDbRestoreInterceptorProvider {
    private final ProtectedEnvironmentService protectedEnvironmentService;

    private final DemoDBService demoDbService;

    private final CopyRestApi copyRestApi;

    private final ClusterNativeApi clusterNativeApi;

    private final DemoDBAgentProvider demoDBAgentProvider;

    private EncryptorService encryptorService;

    /**
     * 构造器
     *
     * @param protectedEnvironmentService protectedEnvironmentService
     * @param demoDbService demoDbService
     * @param copyRestApi copyRestApi
     * @param clusterNativeApi clusterNativeApi
     * @param demoDBAgentProvider demoDBAgentProvider
     */
    public DemoDBRestoreInterceptor(ProtectedEnvironmentService protectedEnvironmentService,
        DemoDBService demoDbService, CopyRestApi copyRestApi, ClusterNativeApi clusterNativeApi,
        DemoDBAgentProvider demoDBAgentProvider) {
        this.protectedEnvironmentService = protectedEnvironmentService;
        this.demoDbService = demoDbService;
        this.copyRestApi = copyRestApi;
        this.clusterNativeApi = clusterNativeApi;
        this.demoDBAgentProvider = demoDBAgentProvider;
    }

    @Autowired
    public void setEncryptorService(EncryptorService encryptorService) {
        this.encryptorService = encryptorService;
    }

    @Override
    public boolean applicable(String object) {
        return ResourceSubTypeEnum.DEMO.getType().equals(object);
    }

    @Override
    public RestoreTask supplyRestoreTask(RestoreTask task) {
        ProtectedEnvironment environment = demoDbService.getEnvironmentById(task.getTargetEnv().getUuid());
        if (!EnvironmentLinkStatusHelper.isOnlineAdaptMultiCluster(environment)) {
            throw new LegoCheckedException(CommonErrorCode.CLUSTER_LINK_STATUS_ERROR,
                "DemoDb  " + environment.getName() + " not online");
        }
        supplyAgent(task);
        supplyNodes(task);
        supplyTargetEnv(task);
        supplyRestoreMode(task);
        supplyAdvancedParams(task);
        supplyAuth(task);
        return task;
    }

    private void supplyAdvancedParams(RestoreTask task) {
        Map<String, String> advancedParams = Optional.ofNullable(task.getAdvanceParams()).orElse(new HashMap<>());
        advancedParams.put(DemoDBConstant.EXTEND_INFO_KEY_TARGET_LOCATION, task.getTargetLocation().getLocation());
        Copy copy = copyRestApi.queryCopyByID(task.getCopyId());
        JSONObject properties = JSONObject.fromObject(copy.getProperties());
        String backupToolTypeVaules = properties.getString(DemoDBConstant.ADVANCE_PARAMS_KEY_TOOL_TYPE);
        advancedParams.put(DemoDBConstant.ADVANCE_PARAMS_KEY_TOOL_TYPE, backupToolTypeVaules);
        advancedParams.put(DemoDBConstant.SPEED_STATISTICS, SpeedStatisticsEnum.APPLICATION.getType());
        task.setAdvanceParams(advancedParams);
    }

    /**
     * 设置恢复模式
     *
     * @param task 恢复任务
     */
    public void supplyRestoreMode(RestoreTask task) {
        Copy copy = copyRestApi.queryCopyByID(task.getCopyId());
        String generatedBy = copy.getGeneratedBy();
        if (CopyGeneratedByEnum.BY_CLOUD_ARCHIVE.value().equals(generatedBy)) {
            task.setRestoreMode(RestoreModeEnum.DOWNLOAD_RESTORE.getMode());
        } else if (CopyGeneratedByEnum.BY_TAPE_ARCHIVE.value().equals(generatedBy)) {
            task.setRestoreMode(RestoreModeEnum.DOWNLOAD_RESTORE.getMode());
        } else {
            task.setRestoreMode(RestoreModeEnum.LOCAL_RESTORE.getMode());
        }
        log.info("build DemoDb copy restore mode. copy id: {}, mode: {}", task.getCopyId(), task.getRestoreMode());
    }

    private void supplyNodes(RestoreTask task) {
        task.getTargetEnv().setNodes(demoDbService.supplyNodes(task.getTargetEnv().getUuid()));
    }

    private void supplyAgent(RestoreTask task) {
        ProtectedEnvironment environment = BeanTools.copy(task.getTargetEnv(), ProtectedEnvironment::new);

        AgentSelectParam agentSelectParam = AgentSelectParam.builder()
            .resource(environment)
            .jobType(JobTypeEnum.RESTORE.getValue())
            .build();
        List<Endpoint> endpointList = demoDBAgentProvider.getSelectedAgents(agentSelectParam);
        log.info("DemoDb restore(requestId:{}) supply agent count:{}", task.getRequestId(), endpointList.size());
        task.setAgents(demoDBAgentProvider.getSelectedAgents(agentSelectParam));
    }

    private void supplyTargetEnv(RestoreTask task) {
        ProtectedEnvironment environment = protectedEnvironmentService.getEnvironmentById(
            task.getTargetEnv().getUuid());
        DemoDBClusterUtils.initProtectEnvOfDemoDbUser(task.getTargetEnv(), environment.getAuth().getAuthKey());
        task.getTargetEnv().getExtendInfo().put(DatabaseConstants.DEPLOY_TYPE, DatabaseDeployTypeEnum.SINGLE.getType());
    }

    private void supplyAuth(RestoreTask task) {
        List<StorageRepository> repositories = task.getRepositories();
        repositories.forEach(
            repository -> DemoDBClusterUtils.buildAuthentication(repository, clusterNativeApi, encryptorService,
                true));
    }
}
