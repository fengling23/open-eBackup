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

import lombok.extern.slf4j.Slf4j;
import openbackup.access.framework.resource.provider.DefaultResourceProvider;
import openbackup.hci.protection.access.constant.HciConstant;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.util.*;

/**
 * Hci环境类ResourceProvider
 *
 */
@Component
@Slf4j
public class HciEnvironmentResourceProvider extends DefaultResourceProvider {
    private ResourceService resourceService;

    @Autowired
    public void setResourceService(ResourceService resourceService) {
        this.resourceService = resourceService;
    }

    @Override
    public boolean supplyDependency(ProtectedResource resource) {
        List<ProtectedResource> agents = resourceService.queryDependencyResources(true,
                HciConstant.AGENTS, Collections.singletonList(resource.getUuid()));
        Map<String, List<ProtectedResource>> dependencies = new HashMap<>();
        dependencies.put(HciConstant.AGENTS, agents);
        resource.setDependencies(dependencies);
        return true;
    }

    @Override
    public boolean applicable(ProtectedResource object) {
        if(Objects.nonNull(object)){
            log.info("HciEnvironmentResourceProvider applicable:{}",object.getSubType());
        }else{
            log.error("HciEnvironmentResourceProvider applicable object is null");
        }
        return ResourceSubTypeEnum.CNWARE.equalsSubType(object.getSubType());
    }
}
