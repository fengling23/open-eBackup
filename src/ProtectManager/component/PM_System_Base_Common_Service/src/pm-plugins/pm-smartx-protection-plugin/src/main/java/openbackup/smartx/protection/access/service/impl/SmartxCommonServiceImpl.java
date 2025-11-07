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
package openbackup.smartx.protection.access.service.impl;

import com.alibaba.fastjson.JSON;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import openbackup.data.protection.access.provider.sdk.base.PageListResponse;
import openbackup.data.protection.access.provider.sdk.resource.*;
import openbackup.smartx.protection.access.constant.SmartxConstant;
import openbackup.smartx.protection.access.service.SmartxCommonService;
import openbackup.smartx.protection.access.util.SmartxUtil;
import openbackup.data.access.client.sdk.api.framework.agent.dto.AgentBaseDto;
import openbackup.data.access.client.sdk.api.framework.agent.dto.AppEnvResponse;
import openbackup.data.access.framework.core.agent.AgentUnifiedService;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.common.utils.json.JsonUtil;

import lombok.extern.slf4j.Slf4j;

import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.stream.Collectors;

/**
 * SmartX类型服务
 *
 */
@Service
@Slf4j
public class SmartxCommonServiceImpl implements SmartxCommonService {
    private final AgentUnifiedService agentUnifiedService;
    private final ResourceService resourceService;
    private static Map<String,List<ProtectedResource>> resourceMap = new HashMap<>();
    /**
     * SmartxCommonServiceImpl
     *
     * @param agentUnifiedService agentUnifiedService
     * @param resourceService resourceService
     */
    public SmartxCommonServiceImpl(AgentUnifiedService agentUnifiedService, ResourceService resourceService) {
        this.agentUnifiedService = agentUnifiedService;
        this.resourceService = resourceService;
    }

    @Override
    public void checkEnvName(String name) {
        SmartxUtil.verifyEnvName(name);
    }

    @Override
    public AppEnvResponse queryClusterInfo(ProtectedEnvironment environment, ProtectedEnvironment agentEnv) {
        return agentUnifiedService.getClusterInfo(environment, agentEnv);
    }

    /**
     * 获取Agent环境信息
     *
     * @param envId 环境uuid
     * @return Agent环境信息
     */
    @Override
    public ProtectedEnvironment getEnvironmentById(String envId) {
        return resourceService.getBasicResourceById(envId)
            .filter(env -> env instanceof ProtectedEnvironment)
            .map(env -> (ProtectedEnvironment) env)
            .orElseThrow(() -> new LegoCheckedException(CommonErrorCode.RESOURCE_IS_NOT_EXIST,
                "Protected environment is not exists!"));
    }

    /**
     * 校验Agent连通性
     *
     * @param environment 环境信息
     * @param agentEnvList agent环境信息列表
     */
    @Override
    public void checkConnectivity(ProtectedEnvironment environment, List<ProtectedEnvironment> agentEnvList) {
        log.info("Start to check connectivity of environment: {}", environment.getUuid());
        AgentBaseDto response = null;
        for (ProtectedEnvironment agentEnv : agentEnvList) {
            response = agentUnifiedService.checkApplication(environment, agentEnv);
            if (!VerifyUtil.isEmpty(response) && SmartxConstant.SUCCESS.equals(response.getErrorCode())) {
                log.info("SmartX check success, uuid: {}, name: {}.", environment.getUuid(), environment.getName());
                return;
            }
        }
        log.error("SmartX check failed, uuid: {}, name: {}.", environment.getUuid(), environment.getName());
        if (VerifyUtil.isEmpty(response) || VerifyUtil.isEmpty(response.getErrorMessage())) {
            throw new LegoCheckedException(CommonErrorCode.AGENT_NETWORK_ERROR, "Agent is empty");
        }
        ActionResult result = JsonUtil.read(response.getErrorMessage(), ActionResult.class);
        throw new LegoCheckedException(Long.parseLong(result.getBodyErr()),
            new String[] {result.getDetailParams().get(0)}, result.getMessage());
    }

    public String buildHostPortsString(List<ProtectedResource> hostList) {
        if (hostList == null || hostList.isEmpty()) {
            return "";
        }

        ObjectMapper objectMapper = new ObjectMapper();
        final String defaultPort = "10201:10206";

        return hostList.stream()
                .map(ProtectedResource::getExtendInfo)
                .filter(Objects::nonNull)
                .map(extendInfo -> extendInfo.get("details"))
                .filter(Objects::nonNull)
                .map(details -> {
                    try {
                        JsonNode node = objectMapper.readTree(details);
                        String ip = node.path("ip").asText(null);
                        if (ip == null || ip.trim().isEmpty()) {
                            return null;
                        }
                        // 提取 port，如果没有则使用默认值
                        String port = node.path("port").asText(defaultPort);

                        return ip + ":" + port;
                    } catch (Exception e) {
                        return null; // 解析失败跳过
                    }
                })
                .filter(Objects::nonNull)
                .collect(Collectors.joining(","));
    }
    @Override
    public void setHostCluster(String resUUID,List<ProtectedResource> hostList){
        resourceMap.put(resUUID,hostList);
    }
    @Override
    public String getHostCluster(String resUUID){
        String conditions="\n" +
                "{\"subType\":[\"SmartXHost\"],\"rootUuid\":\""+resUUID+"\"}";
        Map<String, Object> map = JSONObject.fromObject(conditions).toMap(Object.class);
        log.info("conditions:{}", JSON.toJSONString(conditions));
        ResourceQueryParams context = new ResourceQueryParams();
        context.setPage(Math.max(0, 0));
        context.setSize(Math.max(Math.min(10, 200), 0));
        context.setConditions(map);
        context.setShouldQueryDependency(false);
        context.setShouldQueryAgents(false);
        String isDesesitizationKey = "isDesesitization";
        context.setDesesitization(Boolean.parseBoolean(map.getOrDefault(isDesesitizationKey, "false").toString()));
        map.remove(isDesesitizationKey);
        PageListResponse<ProtectedResource> response = resourceService.query(context);
        response.getRecords().forEach(resourceService::desensitize);
        response.getRecords().forEach(resourceService::appendGroupInfo);
        log.info("getHostCluster,response:{}",response.getRecords().size());
       return  buildHostPortsString(response.getRecords());
    }
}
