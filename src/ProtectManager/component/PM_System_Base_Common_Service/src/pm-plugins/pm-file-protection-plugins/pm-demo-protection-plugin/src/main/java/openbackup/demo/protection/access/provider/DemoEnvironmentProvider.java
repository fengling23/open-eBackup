/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2019-2020. All rights reserved.
 */

package openbackup.demo.protection.access.provider;

import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.DISK;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_PLUGIN_EXT_DIRECTORY;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_PLUGIN_EXT_FILETYPE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_PLUGIN_EXT_PROTOCOL;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.NATIVE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.VOLUME;
import static openbackup.system.base.common.constants.CommonErrorCode.AGENT_NETWORK_ERROR;
import static openbackup.system.base.common.constants.ResExtendConstant.INTERNAL_AGENT_ESN;

import com.huawei.oceanprotect.base.cluster.sdk.dto.MemberClusterBo;
import com.huawei.oceanprotect.base.cluster.sdk.service.MemberClusterService;
import com.huawei.oceanprotect.client.resource.manager.constant.CrmConstant;
import com.huawei.oceanprotect.client.resource.manager.model.AgentApplicationInfo;
import com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant;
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
        // 查询当前状态是否是
        if (VerifyUtil.isEmpty(environment)) {
            throw new LegoCheckedException(CommonErrorCode.ERR_PARAM, "environment can not be null.");
        }
        log.info("Host environment scan, environment uuid: {}", environment.getUuid());
        boolean isReadyInit;
        if (deployTypeService.isCyberEngine()) {
            log.info("Host environment scan, skip init result query in cyber engine deploy type");
            isReadyInit = true;
        } else {
            isReadyInit = queryIsReadyInit();
        }
        if (!isReadyInit) {
            int queryCount = IsmNumberConstant.ONE;
            while (queryCount <= IsmNumberConstant.TEN) {
                CommonUtil.sleep(IsmNumberConstant.ONE, TimeUnit.MINUTES);
                isReadyInit = queryIsReadyInit();
                log.info("query is ready init result: {}", isReadyInit);
                if (isReadyInit) {
                    break;
                }
                queryCount++;
            }
        }
        if (!isReadyInit) {
            log.info("system does not initialize,environment:{}", environment);
        }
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
        boolean isReadyInit = isAgentPluginInit(applicationPlugins, resources);
        log.info("agent plugin is initialized: {}, endPoint is {}", isReadyInit, environment.getEndpoint());
        if (!isReadyInit) {
            int queryCount = IsmNumberConstant.ONE;
            while (queryCount < IsmNumberConstant.TWENTY) {
                CommonUtil.sleep(IsmNumberConstant.THIRTY, TimeUnit.SECONDS);
                resources = agentService.getPlugins(environment.getEndpoint(), environment.getPort());
                isReadyInit = isAgentPluginInit(applicationPlugins, resources);
                log.info("agent plugin is initialized: {}, endPoint is {}, queryCount is {}", isReadyInit,
                    environment.getEndpoint(), queryCount);
                if (isReadyInit) {
                    break;
                }
                queryCount++;
            }
        }
        if (!isReadyInit) {
            // 如果一直不一致，则取最后一次查询结果
            log.info("Agent plugin is not initialized, host is {}", environment.getEndpoint());
        }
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

    private boolean isAgentPluginInit(Set<String> applicationPlugins, List<ProtectedResource> resources) {
        Set<String> pluginTypes = resources.stream()
            .map(e -> StringUtils.removeEnd(e.getSubType(), "Plugin"))
            .collect(Collectors.toSet());
        log.info("Query agent get {} plugins", pluginTypes.size());
        if (applicationPlugins.size() != pluginTypes.size()) {
            return false;
        }
        for (String applicationPlugin : applicationPlugins) {
            if (!pluginTypes.contains(applicationPlugin)) {
                return false;
            }
        }
        return true;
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
        if (scenario != null && scenario.equals(AgentTypeEnum.INTERNAL_AGENT.getValue())) {
            updateInternalAgentStatus(extendInfo.get(ResExtendConstant.INTERNAL_AGENT_ESN),
                environment.getLinkStatus(), environment.getUuid());
            log.debug("internal agent: {} no need to check health.", environment.getUuid());
            return;
        }
        checkResourceOfEnvironment(environment);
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
            } else {
                oldVersionAgentHealthCheck(environment);
            }
            environmentScanHandle(environment);
        } catch (NumberFormatException e) {
            throw new DataProtectionAccessException(CommonErrorCode.NETWORK_CONNECTION_TIMEOUT,
                new String[] {e.getMessage()});
        }
    }

    /**
     * 根据成员节点状态更新内置代理状态，通过抛出异常来设置内置代理状态为离线
     *
     * @param esn esn
     * @param linkStatus linkStatus
     * @param agentId agentID
     */
    private void updateInternalAgentStatus(String esn, String linkStatus, String agentId) {
        log.info("updateInternalAgent original linkStatus:{}, internal agent esn:{}", linkStatus, esn);
        if (VerifyUtil.isEmpty(esn)) {
            log.warn("updateInternalAgentStatus esn is empty");
            return;
        }
        MemberClusterBo memberClusterBo = memberClusterService.getMemberClusterByEsn(esn);
        if (!memberClusterBo.getStatus().equals(ClusterEnum.StatusEnum.ONLINE.getStatus())
            && LinkStatusEnum.ONLINE.getStatus().toString().equals(linkStatus)) {
            log.warn("updateInternalAgent memberCluster status:{}", memberClusterBo.getStatus());
            throw new LegoCheckedException(CommonErrorCode.NETWORK_CONNECTION_TIMEOUT,
                "memberCluster status is offline");
        }
        if (LinkStatusEnum.OFFLINE.getStatus().toString().equals(linkStatus)) {
            triggerScan(agentId);
        }
    }

    private void triggerScan(String agentId) {
        log.info("Start Scan agent: {}", agentId);
        Schedule scheduleBean = new Schedule();
        scheduleBean.setScheduleType(ScheduleType.IMMEDIATE.getType());
        scheduleBean.setAction(ProtectedEnvironmentListener.SCANNING_ENVIRONMENT_V2);
        scheduleBean.setParams(new JSONObject().set("uuid", agentId).toString());
        try {
            scheduleService.startScheduler(scheduleBean);
        } catch (SchedulerException e) {
            // 资源扫描失败不影响正常的健康检查逻辑
            log.warn("Submit scan job failed when healthCheck for agentId: {}", agentId,
                ExceptionUtil.getErrorMessage(e));
        }
    }

    /**
     * 老版本的健康检查
     *
     * @param environment 环境信息
     */
    private void oldVersionAgentHealthCheck(ProtectedEnvironment environment) {
        HostDto host;
        try {
            host = agentService.getHost(environment.getEndpoint(), environment.getPort());
        } catch (FeignException e) {
            log.info("get host error,", ExceptionUtil.getErrorMessage(e));
            throw new DataProtectionAccessException(CommonErrorCode.NETWORK_CONNECTION_TIMEOUT,
                new String[] {e.getMessage()});
        }
        if (VerifyUtil.isEmpty(host.getExtendInfo())) {
            return;
        }
        JSONObject jsonObject = JSONObject.fromObject(host.getExtendInfo());
        Object agentIpList = jsonObject.get(ResourceConstants.AGENT_IP_LIST);
        if (Objects.isNull(agentIpList)) {
            return;
        }
        ProtectedResource updateResource = new ProtectedResource();
        updateResource.setUuid(environment.getUuid());
        updateResource.setExtendInfo(Collections.singletonMap(ResourceConstants.AGENT_IP_LIST, agentIpList.toString()));
        resourceService.updateSourceDirectly(Collections.singletonList(updateResource));
    }

    /**
     * agent是否1.3.0.036之后版本
     *
     * @param version aegnt版本
     * @return 是否满足
     */
    public boolean checkIsNewVersion(String version) {
        return version != null && !version.startsWith("1.2.") && !version.startsWith("1.3.RC1") && !checkBVersion(
            version);
    }

    /**
     * 校验B版本是否满足新的验活
     *
     * @param version agent版本
     * @return 是否满足
     */
    public boolean checkBVersion(String version) {
        if (version.startsWith("1.3.0.")) {
            String bVersion = StringUtils.substringAfterLast(version, "1.3.0.");
            if (StringUtils.isNumeric(bVersion)) {
                return Integer.parseInt(bVersion) < Constants.SPLIT_VERSION;
            }
        }
        return false;
    }

    private void environmentScanHandle(ProtectedEnvironment environment) {
        // 该方法只在 主机由离线转为在线 且该主机没有任何插件信息时触发
        if (!LinkStatusEnum.OFFLINE.getStatus()
            .toString()
            .equals(EnvironmentLinkStatusHelper.getLinkStatusAdaptMultiCluster(environment))) {
            return;
        }
        Map<String, Object> filter = new HashMap<>();
        filter.put("rootUuid", environment.getUuid());
        filter.put("type", "Plugin");
        PageListResponse<ProtectedResource> responses = resourceService.query(0, 1, filter);
        if (responses.getTotalCount() > 0) {
            return;
        }
        log.info(
            "Host environment health check start to environmentScanHandle.Last LinkStatus:{}.Plugins count:{}.UUID:{}",
            EnvironmentLinkStatusHelper.getLinkStatusAdaptMultiCluster(environment), responses.getTotalCount(),
            environment.getUuid());
        JSONObject messageData = new JSONObject();
        messageData.set("uuid", environment.getUuid());
        messageTemplate.send(ProtectedEnvironmentListener.SCANNING_ENVIRONMENT_V2, messageData);
    }

    private void checkResourceOfEnvironment(ProtectedEnvironment environment) {
        ThreadPoolTool.getPool().execute(() -> {
            Map<String, Object> filter = new HashMap<>();
            filter.put(HostConstant.PARENT_UUID, environment.getUuid());
            PageListResponse<ProtectedResource> data;
            List<ProtectedResource> resources = new ArrayList<>();
            int pageNo = 0;
            do {
                data = resourceService.query(pageNo, IsmNumberConstant.HUNDRED, filter);
                data.getRecords().forEach(item -> item.setEnvironment(environment));
                resources.addAll(data.getRecords());
                pageNo++;
            } while (data.getRecords().size() >= IsmNumberConstant.HUNDRED);
            resources.forEach(item -> {
                ResourceProvider provider = providerManager.findProvider(ResourceProvider.class, item, null);
                if (provider != null) {
                    provider.healthCheck(item);
                }
            });
        });
    }

    @Override
    public boolean applicable(String object) {
        // 通用备份代理和SanClient代理走通用备份代理provider
        return Objects.nonNull(object) && ResourceSubTypeEnum.isSelectAgent(object);
    }
}
