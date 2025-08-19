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
package openbackup.demodb.protection.access.provider;

import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import openbackup.demodb.protection.access.service.DemoService;
import openbackup.data.access.framework.agent.DataBaseAgentSelector;
import openbackup.data.protection.access.provider.sdk.agent.AgentSelectParam;
import openbackup.data.protection.access.provider.sdk.base.Endpoint;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.common.utils.json.JsonUtil;

import org.springframework.stereotype.Component;

import java.util.List;

/**
 * Demo的插件选择
 *
 */
@Slf4j
@Component
@AllArgsConstructor
public class DemoDBAgentProvider extends DataBaseAgentSelector {
    private final DemoService demoService;

    @Override
    public List<Endpoint> getSelectedAgents(AgentSelectParam agentSelectParam) {
        log.info("================== GOT HERE======================{}=", JsonUtil.json(agentSelectParam));
        if (ResourceSubTypeEnum.DEMODB.getType().equals(agentSelectParam.getResource().getSubType())) {
            List<Endpoint> ret = super.getSelectedAgents(agentSelectParam);
            log.info("================== GOT HERE END======================{}=", JsonUtil.json(ret));
            return ret;
        }
        List<Endpoint> ret = demoService.getEndpointList(agentSelectParam.getResource().getUuid());
        log.info("================== GOT HERE END2======================{}=", JsonUtil.json(ret));
        return ret;
    }

    @Override
    public boolean applicable(AgentSelectParam agentSelectParam) {
        log.info("================== GOT HERE======================{}=", JsonUtil.json(agentSelectParam));
        String subType = agentSelectParam.getResource().getSubType();
        return ResourceSubTypeEnum.DEMODB.getType().equals(subType)
                || ResourceSubTypeEnum.DEMODB.getType().equals(subType);
    }
}
