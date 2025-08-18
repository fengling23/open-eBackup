/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2019-2020. All rights reserved.
 */

package openbackup.demo.protection.access.provider;

import static openbackup.demo.protection.access.provider.constant.HostConstant.DISK;
import static openbackup.demo.protection.access.provider.constant.HostConstant.FILESET_PLUGIN_EXT_DIRECTORY;
import static openbackup.demo.protection.access.provider.constant.HostConstant.FILESET_PLUGIN_EXT_FILETYPE;
import static openbackup.demo.protection.access.provider.constant.HostConstant.FILESET_PLUGIN_EXT_PROTOCOL;
import static openbackup.demo.protection.access.provider.constant.HostConstant.NATIVE;
import static openbackup.demo.protection.access.provider.constant.HostConstant.VOLUME;
import static openbackup.system.base.common.constants.CommonErrorCode.AGENT_NETWORK_ERROR;
import static openbackup.system.base.common.constants.ResExtendConstant.INTERNAL_AGENT_ESN;

import com.huawei.oceanprotect.base.cluster.sdk.dto.MemberClusterBo;
import com.huawei.oceanprotect.base.cluster.sdk.service.MemberClusterService;
import com.huawei.oceanprotect.client.resource.manager.constant.CrmConstant;
import com.huawei.oceanprotect.client.resource.manager.model.AgentApplicationInfo;
import openbackup.demo.protection.access.provider.constant.HostConstant;
import com.huawei.oceanprotect.system.base.schedule.common.enums.ScheduleType;
import com.huawei.oceanprotect.system.base.schedule.service.SchedulerService;

import com.google.common.collect.Lists;

import feign.FeignException;
import lombok.extern.slf4j.Slf4j;
import openbackup.access.framework.resource.service.ProtectedEnvironmentListener;
import openbackup.data.access.client.sdk.api.framework.agent.dto.AppEnv;
import openbackup.data.access.client.sdk.api.framework.agent.dto.Application;
import openbackup.data.access.client.sdk.api.framework.agent.dto.HostDto;
import openbackup.data.access.client.sdk.api.framework.agent.dto.ListResourceV2Req;
import openbackup.data.access.framework.core.agent.AgentUnifiedService;
import openbackup.data.access.framework.core.common.util.EnvironmentLinkStatusHelper;
import openbackup.data.access.framework.core.manager.ProviderManager;
import openbackup.data.protection.access.provider.sdk.base.PageListResponse;
import openbackup.data.protection.access.provider.sdk.exception.DataProtectionAccessException;
import openbackup.data.protection.access.provider.sdk.resource.BrowseEnvironmentResourceConditions;
import openbackup.data.protection.access.provider.sdk.resource.EnvironmentProvider;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceBrowseProvider;
import openbackup.data.protection.access.provider.sdk.resource.ResourceConstants;
import openbackup.data.protection.access.provider.sdk.resource.ResourceProvider;
import openbackup.data.protection.access.provider.sdk.resource.ResourceScanProvider;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.data.protection.access.provider.sdk.resource.model.AgentTypeEnum;
import openbackup.data.protection.access.provider.sdk.resource.model.ResourceExtendInfoKeyConstants;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.constants.Constants;
import openbackup.system.base.common.constants.FaultEnum;
import openbackup.system.base.common.constants.IsmNumberConstant;
import openbackup.system.base.common.constants.LegoInternalAlarm;
import openbackup.system.base.common.constants.ResExtendConstant;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.thread.ThreadPoolTool;
import openbackup.system.base.common.utils.CommonUtil;
import openbackup.system.base.common.utils.ExceptionUtil;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.common.utils.json.JsonUtil;
import openbackup.system.base.sdk.alarm.CommonAlarmService;
import openbackup.system.base.sdk.cluster.enums.ClusterEnum;
import openbackup.system.base.sdk.resource.enums.LinkStatusEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.sdk.schedule.model.Schedule;
import openbackup.system.base.sdk.system.SystemRestApi;
import openbackup.system.base.sdk.system.model.ConfigStatus;
import openbackup.system.base.service.DeployTypeService;
import openbackup.system.base.util.BeanTools;
import openbackup.system.base.util.MessageTemplate;

import org.apache.commons.lang3.StringUtils;
import org.apache.commons.lang3.time.DateUtils;
import org.quartz.SchedulerException;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.Collections;
import java.util.Date;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;

/**
 * 主机环境注册及资源接入
 *
 * @author w00616953
 * @since 2021-11-29
 */
@Slf4j
@Component
public class DemoEnvironmentProvider implements EnvironmentProvider {
    private static final int DEFAULT_PAGESIZE = 10;

    private static final int LAST_HEART_BEAT = -8;

    private static final String AGENT_HOST_PORT_UNREACHABLE_ALARM_ID = "0x640340000A";

    @Autowired
    private AgentUnifiedService agentService;

    @Autowired
    private ResourceService resourceService;

    @Autowired
    private ProviderManager providerManager;

    @Autowired
    private MessageTemplate<String> messageTemplate;

    @Autowired
    private SystemRestApi systemRestApi;

    @Autowired
    private DeployTypeService deployTypeService;

    @Autowired
    private MemberClusterService memberClusterService;

    @Autowired
    private CommonAlarmService commonAlarmService;

    @Autowired
    private SchedulerService scheduleService;

    @Override
    public List<ProtectedResource> scan(ProtectedEnvironment environment) {
        return doScan(environment);
    }

    private boolean queryIsReadyInit() {
        ConfigStatus configStatus = systemRestApi.getInitConfigInternal();
        return configStatus.getStatus() == IsmNumberConstant.ZERO
            || configStatus.getStatus() == IsmNumberConstant.THREE;
    }

    private List<ProtectedResource> doScan(ProtectedEnvironment environment) {
        List<ProtectedResource> resources = getAgentPlugins(environment);
        // 调用成功，恢复告警
        log.info("clear host({}:{}) alarm.", environment.getEndpoint(), environment.getUuid());
        LegoInternalAlarm alarm = genExpiringAlarm(environment);
        commonAlarmService.clearAlarm(alarm);

        resources.forEach(resource -> resource.setUserId(environment.getUserId()));
        log.info("AgentUnifiedService.getPlugins, resource size: {}", resources.size());

        // 获取所有相关的文件集资源信息，并添加至返回列表
        Map<String, Object> conditions = new HashMap<>();
        conditions.put("rootUuid", environment.getUuid());
        conditions.put("subType", ResourceSubTypeEnum.FILESET.getType());
        PageListResponse<ProtectedResource> filesetResources = resourceService.query(0, DEFAULT_PAGESIZE, conditions);
        if (filesetResources != null) {
            log.info("fileset size: {}", filesetResources.getTotalCount());

            if (filesetResources.getTotalCount() > DEFAULT_PAGESIZE) {
                filesetResources = resourceService.query(0, filesetResources.getTotalCount(), conditions, "");
            }
            resources.addAll(filesetResources.getRecords());
        }
        Collection<ResourceScanProvider> providers = providerManager.findProviders(ResourceScanProvider.class,
            environment);
        providers.forEach(bean -> {
            List<ProtectedResource> protectedResources = Collections.emptyList();
            try {
                protectedResources = bean.scan(environment);
                log.info("host environment provider: {}, scan protectedResources size: {}", bean.getClass().getName(),
                    protectedResources.size());
            } catch (DataProtectionAccessException | LegoCheckedException e) {
                protectedResources.addAll(bean.queryResourceWhenException(environment.getUuid()));
            }
            resources.addAll(protectedResources);
        });
        return resources;
    }

    private List<ProtectedResource> getAgentPlugins(ProtectedEnvironment environment) {
        if (Objects.equals(environment.getSubType(), ResourceSubTypeEnum.VM_BACKUP_AGENT.getType())) {
            return new ArrayList<>();
        }
        String scenario = environment.getExtendInfoByKey(ResourceExtendInfoKeyConstants.EXT_INFO_SCENARIO);
        boolean isInternalAgent = scenario != null && scenario.equals(AgentTypeEnum.INTERNAL_AGENT.getValue());
        List<ProtectedResource> resources = initAgentPluginForEnvironment(environment, isInternalAgent);
        if (isInternalAgent) {
            log.info("internal agent: {} no need to check.", environment.getUuid());
            return resources;
        }
        String applications = environment.getExtendInfoByKey(CrmConstant.AGENT_APPLICATIONS_KEY);
        if (StringUtils.isEmpty(applications)) {
            return resources;
        }
        AgentApplicationInfo applicationInfo = JsonUtil.read(applications, AgentApplicationInfo.class);
        Set<String> applicationPlugins = applicationInfo.getMenus()
            .stream()
            .flatMap(e -> e.getApplications().stream().map(item -> item.getAppValue().split(",")))
            .flatMap(Arrays::stream)
            .collect(Collectors.toSet());
        log.info("Host: {} has {} plugins", environment.getEndpoint(), applicationPlugins.size());
        return resources;
    }

    private List<ProtectedResource> initAgentPluginForEnvironment(ProtectedEnvironment environment,
        boolean isInternalAgent) {
        List<ProtectedResource> resources;
        try {
            resources = agentService.getPlugins(environment.getEndpoint(), environment.getPort());
        } catch (LegoCheckedException exception) {
            // 本节点内置代理也要上报告警
            boolean isLocalNode =
                memberClusterService.getCurrentClusterEsn().equals(environment.getExtendInfo().get(INTERNAL_AGENT_ESN));
            if ((CommonErrorCode.NETWORK_CONNECTION_TIMEOUT == exception.getErrorCode()
                    || AGENT_NETWORK_ERROR == exception.getErrorCode()) && !(isInternalAgent && !isLocalNode)) {
                // 调用不通agent接口时上报告警，检查端口防火墙等
                log.error("Host({}:{}) getPlugins error", environment.getEndpoint(), environment.getUuid(),
                    ExceptionUtil.getErrorMessage(exception));
                LegoInternalAlarm alarm = genExpiringAlarm(environment);
                commonAlarmService.generateAlarm(alarm);
            }
            throw exception;
        }
        return resources;
    }

    private LegoInternalAlarm genExpiringAlarm(ProtectedEnvironment environment) {
        LegoInternalAlarm alarm = new LegoInternalAlarm();
        alarm.setAlarmLevel(FaultEnum.AlarmSeverity.MAJOR);
        alarm.setAlarmTime(System.currentTimeMillis() / IsmNumberConstant.THOUSAND);
        alarm.setAlarmSequence(IsmNumberConstant.ONE);
        alarm.setSourceType(FaultEnum.AlarmResourceType.RESOURCE.getValue());
        String[] params = new String[] {
            environment.getUuid(), environment.getName(), environment.getEndpoint(),
            String.valueOf(environment.getPort())
        };
        alarm.setAlarmId(AGENT_HOST_PORT_UNREACHABLE_ALARM_ID);
        alarm.setAlarmParam(params);
        return alarm;
    }

    @Override
    public void register(ProtectedEnvironment environment) {
    }

    @Override
    public PageListResponse<ProtectedResource> browse(ProtectedEnvironment environment,
        BrowseEnvironmentResourceConditions environmentConditions) {
        ResourceBrowseProvider browseProvider = providerManager.findProvider(ResourceBrowseProvider.class,
            environmentConditions.getResourceType(), null);
        if (browseProvider != null) {
            return browseProvider.browse(environment, environmentConditions);
        }
        return getProtectedResourcePageListResponse(environment, environmentConditions);
    }

    private PageListResponse<ProtectedResource> getProtectedResourcePageListResponse(ProtectedEnvironment environment,
        BrowseEnvironmentResourceConditions conditions) {
        log.info("Start to browse environment(uuid: {}). resourceType: {}. parentId: {}. pageNo: {}. pageSize: {})",
            environment.getUuid(), conditions.getResourceType(), conditions.getParentId(), conditions.getPageNo(),
            conditions.getPageSize());

        // 1. 组装请求体
        ListResourceV2Req listResourceV2Req = getListResourceReq(environment, conditions);

        // 2. 请求
        return agentService.getDetailPageList(conditions.getResourceType(), environment.getEndpoint(),
            environment.getPort(), listResourceV2Req);
    }

    private ListResourceV2Req getListResourceReq(ProtectedEnvironment env,
        BrowseEnvironmentResourceConditions conditions) {
        Map<String, String> extendInfo = new HashMap<>();
        extendInfo.put(FILESET_PLUGIN_EXT_PROTOCOL, env.getOsType());
        if (Objects.equals(ResourceSubTypeEnum.SYSTEM_VOLUME.getType(), conditions.getResourceType())) {
            extendInfo.put(FILESET_PLUGIN_EXT_FILETYPE, VOLUME);
        } else if (isOsRestore(conditions)) {
            extendInfo.put(FILESET_PLUGIN_EXT_FILETYPE, DISK);
        } else {
            extendInfo.put(FILESET_PLUGIN_EXT_FILETYPE, NATIVE);
        }

        extendInfo.put(FILESET_PLUGIN_EXT_DIRECTORY, conditions.getParentId());
        env.setExtendInfo(extendInfo);
        log.info("query resource list by extendInfo: {}.", JSONObject.writeValueAsString(extendInfo));

        AppEnv appEnv = BeanTools.copy(env, AppEnv::new);
        Application application = BeanTools.copy(env, Application::new);
        application.setType(ResourceSubTypeEnum.FILESET.getType());
        application.setSubType(conditions.getResourceType() + "Plugin");

        ListResourceV2Req req = new ListResourceV2Req();
        req.setPageNo(conditions.getPageNo());
        req.setPageSize(conditions.getPageSize());
        req.setAppEnv(appEnv);
        req.setApplications(Lists.newArrayList(application));
        return req;
    }

    private boolean isOsRestore(BrowseEnvironmentResourceConditions conditions) {
        if (StringUtils.isNotEmpty(conditions.getConditions())) {
            JSONObject jsonObject = JSONObject.fromObject(conditions.getConditions());
            return jsonObject.getBoolean(HostConstant.OS_RESTORE_SWITCH, false);
        }
        return false;
    }

    @Override
    public void validate(ProtectedEnvironment environment) {
        if (VerifyUtil.isEmpty(environment)) {
            throw new LegoCheckedException(CommonErrorCode.ERR_PARAM, "environment can not be null.");
        }
        // 内置代理不进行健康检查
        Map<String, String> extendInfo = environment.getExtendInfo();
        String scenario = extendInfo.get(ResourceExtendInfoKeyConstants.EXT_INFO_SCENARIO);
        try {
            // 查看附属信息
            Map<String, String> info = environment.getExtendInfo();
            String esn = memberClusterService.getCurrentClusterEsn();
            String key = ResExtendConstant.AGENT_LAST_UPDATE_TIME + "_" + esn;
            String lastUpdateTime = info.get(key);
            // 上报心跳的逻辑
            if (StringUtils.isNotBlank(lastUpdateTime)) {
                if (info.containsKey(Constants.MANUAL_UNINSTALLATION)) {
                    log.error("Agent already uninstalled, environment uuid: {}", environment.getUuid());
                    throw new LegoCheckedException(CommonErrorCode.NETWORK_CONNECTION_TIMEOUT, "agent uninstalled!");
                }
                Date lastUpdateDate = new Date(Long.parseLong(lastUpdateTime));
                if (DateUtils.addMinutes(new Date(), LAST_HEART_BEAT).compareTo(lastUpdateDate) > 0) {
                    log.error("agent heart beat last update time:{}", lastUpdateDate);
                    throw new LegoCheckedException(CommonErrorCode.NETWORK_CONNECTION_TIMEOUT, "heart beat timeout");
                }
            }
        } catch (NumberFormatException e) {
            throw new DataProtectionAccessException(CommonErrorCode.NETWORK_CONNECTION_TIMEOUT,
                new String[] {e.getMessage()});
        }
    }

    @Override
    public boolean applicable(String object) {
        // 通用备份代理和SanClient代理走通用备份代理provider
        return Objects.nonNull(object) && ResourceSubTypeEnum.isSelectAgent(object);
    }
}
