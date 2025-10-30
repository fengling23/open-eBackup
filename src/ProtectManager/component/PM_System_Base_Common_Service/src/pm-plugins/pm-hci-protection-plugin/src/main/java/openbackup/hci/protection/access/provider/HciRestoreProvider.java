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
package openbackup.hci.protection.access.provider;

import com.alibaba.fastjson.JSON;
import openbackup.data.access.client.sdk.api.framework.agent.dto.HostDto;
import openbackup.data.access.framework.core.agent.AgentUnifiedService;
import openbackup.hci.protection.access.constant.HciConstant;
import openbackup.data.access.framework.core.common.util.RestoreUtil;
import openbackup.data.protection.access.provider.sdk.anti.ransomware.CopyRansomwareService;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.data.protection.access.provider.sdk.enums.RestoreModeEnum;
import openbackup.data.protection.access.provider.sdk.lock.LockResourceBo;
import openbackup.data.protection.access.provider.sdk.lock.LockType;
import openbackup.data.protection.access.provider.sdk.restore.v2.RestoreInterceptorProvider;
import openbackup.data.protection.access.provider.sdk.restore.v2.RestoreTask;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.common.utils.json.JsonUtil;
import openbackup.system.base.sdk.copy.CopyRestApi;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.copy.model.CopyGeneratedByEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import lombok.extern.slf4j.Slf4j;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.stream.Collectors;

/**
 * 功能描述: Hci恢复拦截器
 *
 */
@Slf4j
@Component
public class HciRestoreProvider implements RestoreInterceptorProvider {
    private final CopyRestApi copyRestApi;

    private CopyRansomwareService copyRansomwareService;
    private  AgentUnifiedService agentUnifiedService;
    /**
     * 构造器注入
     *
     * @param copyRestApi copyRestApi
     */
    public HciRestoreProvider(CopyRestApi copyRestApi) {
        this.copyRestApi = copyRestApi;
    }

    @Autowired
    public void setCopyRansomwareService(CopyRansomwareService copyRansomwareService) {
        this.copyRansomwareService = copyRansomwareService;
    }
    @Autowired
    public void setAgentUnifiedService(AgentUnifiedService agentUnifiedService) {
        this.agentUnifiedService = agentUnifiedService;
    }
    @Override
    public boolean applicable(String subType) {
        //log.info("try to applicable restore applicable, subType: {}", subType);
        return ResourceSubTypeEnum.HCI_VM.equalsSubType(subType);
    }

    @Override
    public RestoreTask initialize(RestoreTask task) {
        String taskId = task.getTaskId();
        String targetId = task.getTargetObject().getUuid();
        log.info("Start hci restore interception.TaskId:{}, targetId:{}", taskId, targetId);

        // 填充环境扩展信息
        fillEnvironmentExtendInfo(task);

        // 填充恢复卷信息
        fillSubObjects(task);

        // 填充恢复目标扩展信息
        fillTargetExtendInfo(task);

        // 填充恢复模式
        fillRestoreMode(task);

        // 填充恢复目标位置
        fillRestoreTargetLocation(task);

        log.info("End hci restore interception.TaskId:{}, targetId:{}", taskId, targetId);
        log.info("Restore task: {}", JSON.toJSONString(task));
        return task;
    }

    private void fillRestoreMode(RestoreTask task) {
        Copy copy = copyRestApi.queryCopyByID(task.getCopyId());
        switch (CopyGeneratedByEnum.getByGenerateType(copy.getGeneratedBy())) {
            case BY_CLOUD_ARCHIVE:
                task.setRestoreMode(RestoreModeEnum.REMOTE_RESTORE.getMode());
                break;
            case BY_TAPE_ARCHIVE:
                task.setRestoreMode(RestoreModeEnum.DOWNLOAD_RESTORE.getMode());
                break;
            default:
                task.setRestoreMode(RestoreModeEnum.LOCAL_RESTORE.getMode());
        }
        log.info("Build Hci copy restore mode. TaskId:{}, mode: {}", task.getTaskId(), task.getRestoreMode());
    }

    private void fillTargetExtendInfo(RestoreTask task) {
        String powerState = Optional.ofNullable(task.getAdvanceParams())
            .map(advanceParams -> advanceParams.get(HciConstant.POWER_STATE))
            .orElse(HciConstant.POWER_ON);
        TaskResource protectObject = task.getTargetObject();
        if(protectObject.getSubType().equalsIgnoreCase(HciConstant.RES_TYPE_HCI_HOST)){
            protectObject.setSubType(HciConstant.RES_TYPE_HCI_VM);
            log.info("restore reset hci host  to vm:{}", protectObject.getSubType());
        }
        //task.getTargetEnv().getExtendInfo().put("deployType","1");
        task.getTargetEnv().getExtendInfo().put(HciConstant.DEPLOY_TYPE, HciConstant.SINGLE);
        Map<String, String> proExtendInfo = Optional.ofNullable(protectObject.getExtendInfo()).orElse(new HashMap<>());
        proExtendInfo.put(HciConstant.POWER_STATE, powerState);
    }

    private void fillRestoreTargetLocation(RestoreTask task) {
        TaskResource targetObject = task.getTargetObject();
        String targetLocation = Optional.ofNullable(task.getAdvanceParams())
            .map(advanceParams -> advanceParams.get(HciConstant.RESTORE_LOCATION))
            .orElse(targetObject.getPath());
        targetObject.setTargetLocation(targetLocation);
        String targetLocationType = task.getTargetLocation().getLocation();
        task.getAdvanceParams().put(HciConstant.TARGET_LOCATION, targetLocationType);
    }

    private void fillEnvironmentExtendInfo(RestoreTask task) {
        TaskEnvironment protectEnv = task.getTargetEnv();
        Map<String, String> envExtendInfo = Optional.ofNullable(protectEnv.getExtendInfo()).orElse(new HashMap<>());
        envExtendInfo.put(HciConstant.IS_DELETE_ORIGINAL_VM, "false");

        protectEnv.setExtendInfo(envExtendInfo);
        supplyNodes(task);
    }
    private static TaskEnvironment toTaskEnvironment(HostDto hostDto) {
        String extendInfo = hostDto.getExtendInfo();
        hostDto.setExtendInfo(null);
        TaskEnvironment environment = JsonUtil.read(JsonUtil.json(hostDto), TaskEnvironment.class);
        if (!VerifyUtil.isEmpty(extendInfo)) {
            Map<String, String> extendInfoObj = (Map<String, String>) JsonUtil.read(extendInfo, Map.class);
            environment.setExtendInfo(extendInfoObj);
        }
        return environment;
    }
    public void supplyNodes(RestoreTask restoreTask) {
        log.info("restoreTask.getAgents():{}", JSON.toJSONString(restoreTask.getAgents()));
        List<TaskEnvironment> hostList = restoreTask.getAgents()
                .stream()
                .map(agent -> agentUnifiedService.getHost(agent.getIp(), agent.getPort()))
                .map(HciRestoreProvider::toTaskEnvironment)
                .collect(Collectors.toList());
        restoreTask.getTargetEnv().setNodes(hostList);
    }
    private void fillSubObjects(RestoreTask task) {
        Optional.ofNullable(task.getSubObjects())
            .ifPresent(taskResources -> {
                List<TaskResource> subObjects = taskResources.stream()
                    .map(item -> JSONObject.toBean(item.getName(), TaskResource.class))
                    .collect(Collectors.toList());
                task.setSubObjects(subObjects);
            });
    }

    @Override
    public List<LockResourceBo> getLockResources(RestoreTask task) {
        if (HciConstant.RESTORE_LEVEL_ONE.equals(task.getAdvanceParams().get(HciConstant.RESTORE_LEVEL))) {
            return Collections.singletonList(
                new LockResourceBo(task.getAdvanceParams().get(HciConstant.RESOURCE_LOCK_ID), LockType.WRITE));
        } else if (HciConstant.RESTORE_LEVEL_TWO.equals(task.getAdvanceParams().get(HciConstant.RESTORE_LEVEL))
            && HciConstant.CLEAN_ORIGIN_VM_ONE.equals(task.getAdvanceParams().get(HciConstant.CLEAN_ORIGIN_VM))) {
            return Collections.singletonList(
                new LockResourceBo(task.getAdvanceParams().get(HciConstant.RESOURCE_LOCK_ID), LockType.WRITE));
        } else {
            return Collections.emptyList();
        }
    }

    @Override
    public void restoreTaskCreationPreCheck(RestoreTask task) {
        copyRansomwareService.checkCopyOperationValid(task.getCopyId(),
                RestoreUtil.getRestoreOperation(task.getRestoreType(), task.getTargetLocation()));
    }
    @Override
    public void afterSendTask(RestoreTask task) {
        log.info("afterSendTask, taskId: {}", task.getTaskId());
    }

}
