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

import com.huawei.oceanprotect.system.base.cert.common.constants.CertErrorCode;
import com.huawei.oceanprotect.system.base.cert.util.CertFileUtil;
import com.huawei.oceanprotect.system.base.cert.util.CertUtil;

import com.alibaba.fastjson.JSON;
import com.google.common.collect.Lists;

import lombok.extern.slf4j.Slf4j;
import openbackup.access.framework.resource.service.ProtectedEnvironmentRetrievalsService;
import openbackup.virtualdemo.protection.access.constant.VirtualdemoConstant;
import openbackup.virtualdemo.protection.access.dto.ResourceScanParam;
import openbackup.virtualdemo.protection.access.service.VirtualdemoCommonService;
import openbackup.virtualdemo.protection.access.util.VirtualdemoUtil;
import openbackup.data.access.client.sdk.api.framework.agent.dto.AppEnv;
import openbackup.data.access.client.sdk.api.framework.agent.dto.AppEnvResponse;
import openbackup.data.access.client.sdk.api.framework.agent.dto.Application;
import openbackup.data.access.client.sdk.api.framework.agent.dto.ListResourceV2Req;
import openbackup.data.access.framework.core.agent.AgentUnifiedService;
import openbackup.data.protection.access.provider.sdk.base.Authentication;
import openbackup.data.protection.access.provider.sdk.base.Endpoint;
import openbackup.data.protection.access.provider.sdk.base.PageListResponse;
import openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceBase;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.constants.IsmNumberConstant;
import openbackup.system.base.common.constants.TokenBo;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.ExceptionUtil;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.sdk.resource.enums.LinkStatusEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.util.BeanTools;
import openbackup.system.base.util.DefaultRoleHelper;
import openbackup.system.base.util.OptionalUtil;

import org.apache.commons.collections.CollectionUtils;
import org.apache.commons.collections.MapUtils;
import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Component;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.security.cert.CRL;
import java.security.cert.CRLException;
import java.security.cert.Certificate;
import java.security.cert.CertificateException;
import java.security.cert.CertificateFactory;
import java.security.cert.X509CRL;
import java.security.cert.X509Certificate;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.TreeSet;
import java.util.function.Function;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

/**
 * CNware资源注册扫描
 *
 */
@Component
@Slf4j
public class VirtualdemoEnvironmentProvider implements EnvironmentProvider {
    private final VirtualdemoCommonService virtualdemoCommonService;
    private final ResourceService resourceService;
    private final AgentUnifiedService agentUnifiedService;
    private final ProtectedEnvironmentRetrievalsService envRetrievalsService;
    private final AgentUnifiedService agentService;

    /**
     * 构造器注入
     *
     * @param virtualdemoCommonService cnwareCommonService
     * @param resourceService resourceService
     * @param agentUnifiedService agentUnifiedService
     * @param envRetrievalsService envRetrievalsService
     * @param agentService agentService
     */
    public VirtualdemoEnvironmentProvider(VirtualdemoCommonService virtualdemoCommonService, ResourceService resourceService,
                                          AgentUnifiedService agentUnifiedService, ProtectedEnvironmentRetrievalsService envRetrievalsService,
                                          AgentUnifiedService agentService) {
        this.virtualdemoCommonService = virtualdemoCommonService;
        this.resourceService = resourceService;
        this.agentUnifiedService = agentUnifiedService;
        this.envRetrievalsService = envRetrievalsService;
        this.agentService = agentService;
    }

    /**
     * detect object applicable
     *
     * @param subType object
     * @return detect result
     */
    @Override
    public boolean applicable(String subType) {
        return ResourceSubTypeEnum.VIRTUAL_DEMO.equalsSubType(subType);
    }

    /**
     * 对环境信息进行检查，该接口用于注册受保护环境，修改受保护环境时对环境信息进行验证
     * 比如检查受保护环境与ProtectManager之间的连通性，认证信息是否合法。环境参数是否合法等等
     * 检查不通过抛出com.huawei.oceanprotect.data.protection.access.provider.sdk.exception.DataProtectionAccessException
     *
     * @param environment 受保护环境
     */
    @Override
    public void register(ProtectedEnvironment environment) {
        // 校验同一受保护环境是否被重复注册
        checkEnvironmentRepeat(environment);

        // 校验参数格式，并填充需要从其他模块获取的参数
        checkAndPrepareParam(environment);

        // 获取agent环境信息列表
        List<ProtectedEnvironment> agentEnvList = getAgentEnvironment(environment);

        // 检查连通性
        checkConnectivity(environment, agentEnvList);

        // 特性需要从agent中查询版本信息并回填到environment中
        updateEnvironment(environment, agentEnvList);

        // 更新环境状态
        updateStatus(environment);
    }

    private void checkAndPrepareParam(ProtectedEnvironment environment) {
        log.info("Check and prepare param start, uuid: {}, name: {}", environment.getUuid(), environment.getName());

        // 检查环境信息
        checkEnvironment(environment);

        // 检查注册时用户所填endpoint和port
        checkEndpointAndPort(environment);

        // 填充资源扫描频率，默认1小时，范围1~72小时
        fillScanInterval(environment);
    }

    private void checkEnvironment(ProtectedEnvironment environment) {
        virtualdemoCommonService.checkEnvName(environment.getName());
    }

    private void checkEndpointAndPort(ProtectedEnvironment environment) {
        log.info("Start to check ip and port in environment: {}.", environment.getName());
        VirtualdemoUtil.checkEndpoint(environment.getEndpoint());
        VirtualdemoUtil.checkPort(environment.getPort());
    }

    private void fillScanInterval(ProtectedEnvironment environment) {
        Map<String, String> extendInfo = environment.getExtendInfo();
        int interval = Integer.parseInt(extendInfo.get(VirtualdemoConstant.RESCAN_INTERVAL_IN_SEC));
        if (interval < VirtualdemoConstant.SCAN_INTERVAL_MIN || interval > VirtualdemoConstant.SCAN_INTERVAL_MAX) {
            log.info("Resource scan interval is out of range, set to the default value 1 hour. env name:{}, uuid:{}",
                environment.getName(), environment.getUuid());
            environment.setScanInterval(VirtualdemoConstant.SCAN_INTERVAL_DEFAULT);
            return;
        }
        environment.setScanInterval(interval);
    }

    private List<ProtectedEnvironment> getAgentEnvironment(ProtectedEnvironment environment) {
        log.info("Start to get agent info of environment: {}", environment.getUuid());
        List<ProtectedResource> agents = environment.getDependencies().get(VirtualdemoConstant.AGENTS);
        if (VerifyUtil.isEmpty(agents)) {
            throw new LegoCheckedException(CommonErrorCode.AGENT_NOT_EXIST, "Agent is not exists.");
        }
        List<ProtectedEnvironment> agentsEnvList = new ArrayList<>();
        for (ProtectedResource agent : agents) {
            try {
                ProtectedEnvironment agentEnv = virtualdemoCommonService.getEnvironmentById(agent.getUuid());
                if (VerifyUtil.isEmpty(agentEnv)) {
                    throw new LegoCheckedException(CommonErrorCode.AGENT_NOT_EXIST, "Get agent environment failed.");
                }
                agentsEnvList.add(agentEnv);
            } catch (LegoCheckedException e) {
                log.error("Query agent environment error, agentId:{}.", agent.getUuid(), e);
            }
        }
        return agentsEnvList;
    }

    private void checkConnectivity(ProtectedEnvironment environment, List<ProtectedEnvironment> agentEnvList) {
        virtualdemoCommonService.checkConnectivity(environment, agentEnvList);
    }

    private void updateEnvironment(ProtectedEnvironment environment, List<ProtectedEnvironment> agentEnvList) {
        // 设置版本号
        setVersion(environment, agentEnvList);
    }

    private void setVersion(ProtectedEnvironment environment, List<ProtectedEnvironment> agentEnvList) {
        for (ProtectedEnvironment agentEnv : agentEnvList) {
            try {
                AppEnvResponse appEnvResponse = virtualdemoCommonService.queryClusterInfo(environment, agentEnv);
                if (Objects.isNull(appEnvResponse) || MapUtils.isEmpty(appEnvResponse.getExtendInfo())) {
                    throw new LegoCheckedException(CommonErrorCode.VERSION_ERROR, "get cluster version failed.");
                }
                if (!appEnvResponse.getExtendInfo().get(VirtualdemoConstant.PRODUCT_VERSION).isEmpty()) {
                    environment.setVersion(appEnvResponse.getExtendInfo().get(VirtualdemoConstant.PRODUCT_VERSION));
                    return;
                }
            } catch (LegoCheckedException e) {
                log.error("Query CNware resource error, envid:{}.", environment.getUuid(), e);
            }
        }
        throw new LegoCheckedException(CommonErrorCode.NETWORK_CONNECTION_TIMEOUT,
            "CNware connection check failed.");
    }

    private void checkEnvironmentRepeat(ProtectedEnvironment env) {
        if (StringUtils.isNotBlank(env.getUuid())) {
            log.info("Update env(uuid: {}, name: {}), no need check repeat.", env.getUuid(), env.getName());
            return;
        }
        Map<String, Object> condition = new HashMap<>();
        condition.put(VirtualdemoConstant.SUBTYPE, env.getSubType());
        String envIp = env.getEndpoint();
        condition.put(VirtualdemoConstant.ENDPOINT, envIp);
        PageListResponse<ProtectedResource> registeredEnv = resourceService.query(0, 1, condition);
        if (registeredEnv.getTotalCount() > 0) {
            log.info("The env with IP({}) has been registered.", envIp);
            throw new LegoCheckedException(CommonErrorCode.PROTECTED_ENV_REPEATED, "Env has registered");
        }
    }

    private void updateStatus(ProtectedEnvironment env) {
        env.setPath(Optional.ofNullable(env.getPath()).orElse(env.getEndpoint()));
        env.setLinkStatus(LinkStatusEnum.ONLINE.getStatus().toString());
    }

    /**
     * 受保护环境健康状态检查，
     * 状态异常抛出com.huawei.oceanprotect.data.protection.access.provider.sdk.exception.DataProtectionAccessException，
     * 并返回具体的错误码
     *
     * @param environment 受保护环境
     */
    @Override
    public void validate(ProtectedEnvironment environment) {
        List<ProtectedEnvironment> agentEnvList = getAgentEnvironment(environment);
        checkConnectivity(environment, agentEnvList);
    }

    // 填充Resource的path
    private List<ProtectedResource> fillResourcePath(
        List<ProtectedResource> resourceList, ProtectedEnvironment environment) {
        log.info("CNware resource fillResourcePath start, environment id: {}", environment.getUuid());
        Map<String, ProtectedResource> resourceMap = new HashMap<>(resourceList.size() + VirtualdemoConstant.ONE);
        resourceMap.put(environment.getUuid(), environment);
        for (ProtectedResource resource : resourceList) {
            resourceMap.put(resource.getUuid(), resource);
        }
        List<ProtectedResource> validResources = new ArrayList<>(resourceList.size());
        for (ProtectedResource resource : resourceList) {
            if (!resourceMap.containsKey(resource.getParentUuid())) {
                log.error("Resource parent does not exist, resource: {}.", buildPrintInfo(resource));
                resourceMap.remove(resource.getUuid());
                continue;
            }
            ProtectedResource parent = resourceMap.get(resource.getParentUuid());
            String parentPath = Optional.ofNullable(parent.getPath()).orElse(parent.getName());
            resource.setPath(parentPath + File.separator + resource.getName());
            validResources.add(resource);
        }
        return validResources;
    }

    private String buildPrintInfo(ProtectedResource resource) {
        return "uuid: " + resource.getUuid() + ", " + "name: " + resource.getName() + ", " + "type: "
            + resource.getType() + ", " + "subType: " + resource.getSubType() + ", " + "parentUuid: "
            + resource.getParentUuid() + ", " + "parentName: " + resource.getParentName();
    }

    @Override
    public List<ProtectedResource> scan(ProtectedEnvironment environment) {
        log.info("Scan environment start, environment id: {}", environment.getUuid());
        ResourceScanParam resourceScanParam = new ResourceScanParam();
        resourceScanParam.setEnvironment(environment);
        return scanByAgent(this::scanResourceByAgent, resourceScanParam);
    }

    List<ProtectedResource> scanByAgent(Function<ResourceScanParam, List<ProtectedResource>> scanMethod,
        ResourceScanParam resourceScanParam) {
        List<ProtectedEnvironment> agents = getAllAgents(resourceScanParam.getEnvironment());
        LegoCheckedException legoCheckedException = new LegoCheckedException(CommonErrorCode.AGENT_NETWORK_ERROR,
            "Resource scan failed.");
        for (ProtectedResource agent : agents) {
            try {
                resourceScanParam.setEndpoint(getAgentEndpoint(agent.getUuid()));
                return scanMethod.apply(resourceScanParam);
            } catch (LegoCheckedException exception) {
                log.error("Scan resources by agent:{} failed.",
                    agent.getUuid(), ExceptionUtil.getErrorMessage(exception));
                legoCheckedException = exception;
            }
        }
        throw legoCheckedException;
    }

    private List<ProtectedEnvironment> getAllAgents(ProtectedEnvironment env) {
        Map<ProtectedResource, List<ProtectedEnvironment>> map =
            envRetrievalsService.collectConnectableResources(env.getUuid());
        return map.values().stream().flatMap(List::stream).collect(Collectors.toList());
    }

    private Endpoint getAgentEndpoint(String agentId) {
        Optional<ProtectedResource> optResource = resourceService.getResourceById(agentId);
        return optResource.flatMap(OptionalUtil.match(ProtectedEnvironment.class))
            .map(env -> new Endpoint(env.getUuid(), env.getEndpoint(), env.getPort()))
            .orElseThrow(() -> new LegoCheckedException(CommonErrorCode.AGENT_NOT_EXIST, "Agent is empty"));
    }

    private List<ProtectedResource> scanResourceByAgent(ResourceScanParam resourceScanParam) {
        Endpoint endpoint = resourceScanParam.getEndpoint();
        ProtectedEnvironment environment = resourceScanParam.getEnvironment();
        log.info("Start to scan environment, agentId:{}, envId:{}", endpoint.getId(), environment.getUuid());

        // 扫描资源
        List<ProtectedResource> demoVmResources = doScanResources(endpoint, Lists.newArrayList(),
                ResourceSubTypeEnum.VIRTUAL_DEMO_VM.getType(), environment);

        List<ProtectedResource> resources = Lists.newArrayList();
        resources.addAll(demoVmResources);
        resources = fillResourcePath(Lists.newArrayList(resources), environment);
        log.info("finish scan environment, agentId:{}, envId:{}", endpoint.getId(), environment.getUuid());
        return resources;
    }

    private List<ProtectedResource> doScanResources(Endpoint endpoint, List<Application> applications,
        String condition, ProtectedEnvironment env) {
        log.info("doScanResources start, environment id: {}", env.getUuid());
        int page = VirtualdemoConstant.ZERO;
        int size = VirtualdemoConstant.PAGE_SIZE;
        ListResourceV2Req request = new ListResourceV2Req();
        request.setPageSize(size);
        request.setPageNo(page);
        request.setAppEnv(BeanTools.copy(env, AppEnv::new));
        request.setApplications(applications);
        Map<String, String> conditions = new HashMap<>();
        conditions.put(VirtualdemoConstant.RESOURCE_TYPE_KEY, condition);
        conditions.put(VirtualdemoConstant.IS_TREE, String.valueOf(VirtualdemoConstant.ZERO));
        request.setConditions(JSON.toJSONString(conditions));
        PageListResponse<ProtectedResource> response;
        List<ProtectedResource> scanResources = Lists.newArrayList();
        do {
            page++;
            request.setPageNo(page);
            response = agentService.getDetailPageList(env.getSubType(), endpoint.getIp(), endpoint.getPort(), request);
            List<ProtectedResource> protectedResources = response.getRecords();
            if (CollectionUtils.isEmpty(protectedResources)) {
                break;
            }
            scanResources.addAll(protectedResources);

            // 将最后一条记录id作为下次查询的标记
            if (VirtualdemoConstant.RES_TYPE_VIRTUAL_DEMO_VM.equals(condition)) {
                conditions.put(VirtualdemoConstant.SCAN_MARKER_KEY,
                    protectedResources.get(protectedResources.size() - 1).getUuid());
                request.setConditions(JSON.toJSONString(conditions));
            }
        } while (response.getTotalCount() >= size * page);

        // 根据uuid去重
        scanResources = scanResources.stream()
            .peek(resource -> resource.setRootUuid(env.getUuid()))
            .collect(Collectors.collectingAndThen(Collectors.toCollection(
                () -> new TreeSet<>(Comparator.comparing(ResourceBase::getUuid))), Lists::newArrayList));
        log.info("scan resources success, condition:{}, total:{}", condition, scanResources.size());
        return scanResources;
    }
}
