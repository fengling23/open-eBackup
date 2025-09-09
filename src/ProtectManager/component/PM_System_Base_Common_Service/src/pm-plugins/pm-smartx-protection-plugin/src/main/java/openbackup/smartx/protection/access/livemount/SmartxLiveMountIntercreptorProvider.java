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
package openbackup.smartx.protection.access.livemount;

import openbackup.smartx.protection.access.constant.SmartxConstant;
import openbackup.smartx.protection.access.service.SmartxCommonService;
import openbackup.data.protection.access.provider.sdk.base.v2.StorageRepository;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.data.protection.access.provider.sdk.livemount.LiveMountCancelTask;
import openbackup.data.protection.access.provider.sdk.livemount.LiveMountCreateTask;
import openbackup.data.protection.access.provider.sdk.livemount.LiveMountInterceptorProvider;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.system.base.common.constants.LegoNumberConstant;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.sdk.copy.CopyRestApi;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.util.BeanTools;

import lombok.extern.slf4j.Slf4j;

import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Map;

/**
 * 功能描述 SmartX 即时挂载provider
 *
 */
@Slf4j
@Component
public class SmartxLiveMountIntercreptorProvider implements LiveMountInterceptorProvider {
    private final SmartxCommonService smartxCommonService;

    private final CopyRestApi copyRestApi;

    /**
     * 构造器注入
     *
     * @param copyRestApi copyRestApi
     * @param smartxCommonService smartxCommonService
     */
    public SmartxLiveMountIntercreptorProvider(SmartxCommonService smartxCommonService, CopyRestApi copyRestApi) {
        this.smartxCommonService = smartxCommonService;
        this.copyRestApi = copyRestApi;
    }

    @Override
    public boolean applicable(String subType) {
        return ResourceSubTypeEnum.SMARTX_VM.equalsSubType(subType);
    }

    @Override
    public Integer getLiveMountNumLimit() {
        return LegoNumberConstant.THIRTY_TWO;
    }

    @Override
    public void initialize(LiveMountCreateTask task) {
        log.info("Start live mount create task, requestId is {}", task.getRequestId());
        TaskResource targetObject = task.getTargetObject();
        String rootUuid = SmartxConstant.RES_TYPE_SMARTX_HOST.equals(targetObject.getSubType())
            ? targetObject.getRootUuid()
            : targetObject.getUuid();
        ProtectedEnvironment targetEnv = smartxCommonService.getEnvironmentById(rootUuid);
        task.setTargetEnv(BeanTools.copy(targetEnv, TaskEnvironment::new));
        task.getTargetEnv().getExtendInfo().put(SmartxConstant.DEPLOY_TYPE, SmartxConstant.SINGLE);

        // 填充fileSystemShareInfo
        List<StorageRepository> repositories = task.getRepositories();
        Map<String, Object> advanceParams = task.getAdvanceParams();
        Object fileSystemShareInfo = advanceParams.get("fileSystemShareInfo");
        JSONArray fileSystemShareInfoList = JSONArray.fromObject(fileSystemShareInfo);
        for (StorageRepository repository : repositories) {
            repository.getExtendInfo().put("fileSystemShareInfo", fileSystemShareInfoList.get(0));
        }
        log.info("SmartX live mount check success with repository, requestId is {}", task.getRequestId());
    }

    @Override
    public void finalize(LiveMountCancelTask task) {
        log.info("Start live mount cancel task, requestId is {}", task.getRequestId());
        // 根据targetObject，设置TargetEnv
        TaskResource targetObject = task.getTargetObject();
        String rootUuid = SmartxConstant.RES_TYPE_SMARTX_HOST.equals(targetObject.getSubType())
            ? targetObject.getRootUuid()
            : targetObject.getUuid();
        ProtectedEnvironment targetEnv = smartxCommonService.getEnvironmentById(rootUuid);
        task.setTargetEnv(BeanTools.copy(targetEnv, TaskEnvironment::new));
        task.getTargetEnv().getExtendInfo().put(SmartxConstant.DEPLOY_TYPE, SmartxConstant.SINGLE);
    }

    @Override
    public boolean isSupportCheckCopyOperation() {
        return true;
    }

    /**
     * 是否刷新资源
     *
     * @return 要或者不
     */
    @Override
    public boolean isRefreshTargetEnvironment() {
        return false;
    }
}
