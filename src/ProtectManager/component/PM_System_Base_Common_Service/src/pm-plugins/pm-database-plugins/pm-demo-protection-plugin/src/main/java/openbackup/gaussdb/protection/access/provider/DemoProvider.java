/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package openbackup.demo.protection.access.provider;

import lombok.extern.slf4j.Slf4j;
import openbackup.access.framework.resource.util.EnvironmentParamCheckUtil;
import openbackup.demo.protection.access.constant.DamengConstant;
import openbackup.demo.protection.access.service.DamengService;
import openbackup.demo.protection.access.util.DamengParamCheckUtil;
import openbackup.data.access.client.sdk.api.framework.agent.dto.NodeInfo;
import openbackup.data.access.framework.core.manager.ProviderManager;
import openbackup.data.protection.access.provider.sdk.plugin.PluginConfigManager;
import openbackup.data.protection.access.provider.sdk.resource.ActionResult;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ResourceCheckContext;
import openbackup.data.protection.access.provider.sdk.resource.ResourceConnectionCheckProvider;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.database.base.plugin.common.DatabaseConstants;
import openbackup.database.base.plugin.provider.DatabaseEnvironmentProvider;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.constants.IsmNumberConstant;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.common.utils.UUIDGenerator;
import openbackup.system.base.sdk.resource.enums.LinkStatusEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.springframework.stereotype.Component;

import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
import java.util.Set;

/**
 * demo单节点注册
 *
 * @author lWX1100347
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-06-13
 */
@Slf4j
@Component
public class DemoProvider extends DatabaseEnvironmentProvider {

    /**
     * 构造方法
     *
     * @param providerManager provider管理器
     * @param pluginConfigManager 插件配置管理器
     * @param demoService demo资源服务接口
     * @param resourceService 资源服务
     */
    public DemoProvider(ProviderManager providerManager, PluginConfigManager pluginConfigManager,
        DamengService demoService, ResourceService resourceService) {
        super(providerManager, pluginConfigManager);
    }

    @Override
    public boolean applicable(String resourceSubType) {
        return ResourceSubTypeEnum.DEMO.getType().equals(resourceSubType);
    }

    @Override
    public void register(ProtectedEnvironment environment) {
        log.info("start to check demo single node: {}.", environment.getName());
    }

}
