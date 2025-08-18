/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2021-2022. All rights reserved.
 */

package openbackup.demo.protection.access.provider;

import com.google.common.collect.ImmutableList;

import lombok.extern.slf4j.Slf4j;
import openbackup.access.framework.resource.provider.DefaultResourceProvider;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.springframework.stereotype.Component;

/**
 * 功能描述: HostAgentProvider 主机代理provider
 *
 * @author t30028453
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-12-30
 */
@Slf4j
@Component
public class DemoAgentProvider extends DefaultResourceProvider {
    private static final ImmutableList<String> AGENT_LIST = ImmutableList.of(
            ResourceSubTypeEnum.DB_BACKUP_AGENT.getType(),
            ResourceSubTypeEnum.VM_BACKUP_AGENT.getType(),
            ResourceSubTypeEnum.U_BACKUP_AGENT.getType()
            );

    @Override
    public boolean applicable(ProtectedResource resource) {
        return resource != null && AGENT_LIST.contains(resource.getSubType());
    }

    @Override
    public boolean supplyDependency(ProtectedResource resource) {
        return true;
    }

    @Override
    public void cleanUnmodifiableFieldsWhenUpdate(ProtectedResource resource) {
        log.info("host agent clean unmodifiable fields. resource id:{}", resource.getUuid());
        resource.setRootUuid(null);
        resource.setUserId(null);
        resource.setAuthorizedUser(null);
        resource.setParentUuid(null);
        resource.setParentName(null);
        resource.setCreatedTime(null);
        resource.setProtectionStatus(null);
    }
}