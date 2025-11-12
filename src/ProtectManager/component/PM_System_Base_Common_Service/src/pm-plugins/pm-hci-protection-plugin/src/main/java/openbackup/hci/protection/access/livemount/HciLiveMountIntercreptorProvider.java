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
package openbackup.hci.protection.access.livemount;

import com.alibaba.fastjson.JSON;
import openbackup.data.access.client.sdk.api.framework.agent.dto.HostDto;
import openbackup.data.access.framework.core.agent.AgentUnifiedService;
import openbackup.data.protection.access.provider.sdk.base.v2.BaseTask;
import openbackup.data.protection.access.provider.sdk.base.v2.StorageRepository;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.data.protection.access.provider.sdk.livemount.LiveMountCancelTask;
import openbackup.data.protection.access.provider.sdk.livemount.LiveMountCreateTask;
import openbackup.data.protection.access.provider.sdk.livemount.LiveMountInterceptorProvider;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.hci.protection.access.constant.HciConstant;
import openbackup.hci.protection.access.service.HciCommonService;
import openbackup.system.base.common.constants.LegoNumberConstant;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.common.utils.json.JsonUtil;
import openbackup.system.base.sdk.copy.CopyRestApi;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.util.BeanTools;

import lombok.extern.slf4j.Slf4j;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

/**
 * 功能描述 Hci 即时挂载provider
 *
 */
@Slf4j
@Component
public class HciLiveMountIntercreptorProvider implements LiveMountInterceptorProvider {
    private final HciCommonService hciCommonService;

    private final CopyRestApi copyRestApi;
    private AgentUnifiedService agentUnifiedService;
    /**
     * 构造器注入
     *
     * @param copyRestApi copyRestApi
     * @param hciCommonService hciCommonService
     */
    public HciLiveMountIntercreptorProvider(HciCommonService hciCommonService, CopyRestApi copyRestApi) {
        this.hciCommonService = hciCommonService;
        this.copyRestApi = copyRestApi;
    }
    @Autowired
    public void setAgentUnifiedService(AgentUnifiedService agentUnifiedService) {
        this.agentUnifiedService = agentUnifiedService;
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
    public void supplyNodes(BaseTask baseTask) {
        log.info("restoreTask.getAgents():{}", JSON.toJSONString(baseTask.getAgents()));
        List<TaskEnvironment> hostList = baseTask.getAgents()
                .stream()
                .map(agent -> agentUnifiedService.getHost(agent.getIp(), agent.getPort()))
                .map(HciLiveMountIntercreptorProvider::toTaskEnvironment)
                .collect(Collectors.toList());
        log.info("hostList:{}", JSON.toJSONString(hostList));
        baseTask.getTargetEnv().setNodes(hostList);
    }
    @Override
    public boolean applicable(String subType) {
        return ResourceSubTypeEnum.HCI_VM.equalsSubType(subType);
    }

    @Override
    public Integer getLiveMountNumLimit() {
        return LegoNumberConstant.THIRTY_TWO;
    }

    @Override
    public void initialize(LiveMountCreateTask task) {
        log.info("Start live mount create task, requestId is {}", task.getRequestId());
        TaskResource targetObject = task.getTargetObject();
        String rootUuid = HciConstant.RES_TYPE_HCI_HOST.equals(targetObject.getSubType())
            ? targetObject.getRootUuid()
            : targetObject.getUuid();
        ProtectedEnvironment targetEnv = hciCommonService.getEnvironmentById(rootUuid);
        task.setTargetEnv(BeanTools.copy(targetEnv, TaskEnvironment::new));
        task.getTargetEnv().getExtendInfo().put(HciConstant.DEPLOY_TYPE, HciConstant.SINGLE);

        // 填充fileSystemShareInfo
        List<StorageRepository> repositories = task.getRepositories();
        Map<String, Object> advanceParams = task.getAdvanceParams();
        Object fileSystemShareInfo = advanceParams.get("fileSystemShareInfo");
        JSONArray fileSystemShareInfoList = JSONArray.fromObject(fileSystemShareInfo);
        for (StorageRepository repository : repositories) {
            repository.getExtendInfo().put("fileSystemShareInfo", fileSystemShareInfoList.get(0));
        }
        supplyNodes(task);
        log.info("HCI live mount check success with repository, requestId is {}", task.getRequestId());
    }

    @Override
    public void finalize(LiveMountCancelTask task) {
        log.info("Start live mount cancel task, requestId is {}", task.getRequestId());
        // 根据targetObject，设置TargetEnv
        TaskResource targetObject = task.getTargetObject();
        String rootUuid = HciConstant.RES_TYPE_HCI_HOST.equals(targetObject.getSubType())
            ? targetObject.getRootUuid()
            : targetObject.getUuid();
        ProtectedEnvironment targetEnv = hciCommonService.getEnvironmentById(rootUuid);
        task.setTargetEnv(BeanTools.copy(targetEnv, TaskEnvironment::new));
        task.getTargetEnv().getExtendInfo().put(HciConstant.DEPLOY_TYPE, HciConstant.SINGLE);
        supplyNodes(task);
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
