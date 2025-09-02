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
package openbackup.db2.protection.access.provider.copy;

import com.huawei.oceanprotect.copy.sdk.CopyEntityService;

import openbackup.data.access.framework.core.copy.CopyManagerService;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.data.protection.access.provider.sdk.verify.CopyVerifyTask;
import openbackup.database.base.plugin.common.DatabaseConstants;
import openbackup.database.base.plugin.enums.DatabaseDeployTypeEnum;
import openbackup.database.base.plugin.service.InstanceResourceService;
import openbackup.db2.protection.access.enums.Db2ClusterTypeEnum;
import openbackup.db2.protection.access.service.Db2Service;
import openbackup.system.base.common.utils.UUIDGenerator;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.junit.Assert;
import org.junit.Test;
import org.mockito.Mockito;
import org.powermock.api.mockito.PowerMockito;

import java.util.HashMap;
import java.util.Map;

/**
 * {@link Db2CopyVerifyInterceptorProvider} 测试类
 *
 */
public class Db2CopyVerifyInterceptorProviderTest {
    private final InstanceResourceService instanceResourceService = PowerMockito.mock(InstanceResourceService.class);

    private final Db2Service db2Service = PowerMockito.mock(Db2Service.class);

    private final CopyManagerService copyManagerService = PowerMockito.mock(CopyManagerService.class);

    private final CopyEntityService copyEntityService = PowerMockito.mock(CopyEntityService.class);

    Db2CopyVerifyInterceptorProvider provider = new Db2CopyVerifyInterceptorProvider(
            instanceResourceService, db2Service, copyManagerService, copyEntityService);

    /**
     * 用例场景：框架调用到db2的副本校验
     * 前置条件：applicable输入资源
     * 检查点：是否返回true
     */
    @Test
    public void applicable_db2_copy_verify_provider_success() {
        Assert.assertTrue(provider.applicable(ResourceSubTypeEnum.DB2_DATABASE.getType()));
        Assert.assertTrue(provider.applicable(ResourceSubTypeEnum.DB2_TABLESPACE.getType()));
    }

    /**
     * 用例场景：db2副本校验拦截器设置参数
     * 前置条件：参数正常
     * 检查点：参数设置正确
     */
    @Test
    public void execute_interceptor_success() {
        TaskResource taskResource = new TaskResource();
        TaskEnvironment taskEnvironment = new TaskEnvironment();
        Map<String, String> extendInfo = new HashMap<>();
        extendInfo.put(DatabaseConstants.CLUSTER_TYPE, Db2ClusterTypeEnum.SINGLE.getType());
        taskEnvironment.setExtendInfo(extendInfo);
        Mockito.when(copyManagerService.buildTaskResource(Mockito.any())).thenReturn(taskResource);
        Mockito.when(copyManagerService.buildTaskEnvironment(Mockito.any())).thenReturn(taskEnvironment);
        Mockito.when(copyEntityService.queryCopyByID(Mockito.any())).thenReturn(new Copy());
        CopyVerifyTask copyVerifyTask = provider.interceptor(mockTask());
        Assert.assertEquals(DatabaseDeployTypeEnum.SINGLE.getType(), copyVerifyTask.getTargetEnv().getExtendInfo().get(
            DatabaseConstants.DEPLOY_TYPE));
    }

    private CopyVerifyTask mockTask() {
        CopyVerifyTask task = new CopyVerifyTask();
        task.setTaskId(UUIDGenerator.getUUID());
        TaskResource taskResource = new TaskResource();
        taskResource.setUuid(UUIDGenerator.getUUID());
        task.setTargetObject(taskResource);
        TaskEnvironment taskEnvironment = new TaskEnvironment();
        taskEnvironment.setExtendInfo(new HashMap<>());
        task.setTargetEnv(taskEnvironment);
        return task;
    }
}