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
package openbackup.data.access.framework.core.common.util;

import com.huawei.oceanprotect.base.cluster.sdk.service.MemberClusterService;

import com.fasterxml.jackson.core.type.TypeReference;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.backup.ResourceExtendInfoConstants;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.EnvironmentConnectionResult;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.system.base.common.exception.DataMoverCheckedException;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.common.utils.json.JsonUtil;
import openbackup.system.base.sdk.resource.enums.LinkStatusEnum;
import openbackup.system.base.util.BeanTools;

import org.springframework.stereotype.Component;

import java.util.Map;
import java.util.Objects;
import java.util.Optional;

/**
 * 资源受保护状态获取工具类
 *
 */
@Component
@Slf4j
public class EnvironmentLinkStatusHelper {
    private static MemberClusterService memberClusterService;

    private EnvironmentLinkStatusHelper(MemberClusterService memberClusterService) {
        EnvironmentLinkStatusHelper.memberClusterService = memberClusterService;
    }

    /**
     * 获取受保护环境的连接状态，适配多集群场景，获取单个节点对环境的连通状态
     *
     * @param protectedEnvironment 受保护环境
     * @return 连接状态
     */
    public static String getLinkStatusAdaptMultiCluster(ProtectedEnvironment protectedEnvironment) {
        if (memberClusterService.clusterEstablished()) {
            String localEsn = memberClusterService.getCurrentClusterEsn();
            return getLinkStatusByTargetEsn(protectedEnvironment
                    .getExtendInfoByKey(ResourceExtendInfoConstants.CONNECTION_RESULT_KEY), localEsn)
                    .orElse(protectedEnvironment.getLinkStatus());
        }
        return protectedEnvironment.getLinkStatus();
    }

    /**
     * 获取受保护环境与目标target的连接状态，适配多集群场景，获取单个节点对环境的连通状态
     *
     * @param protectedEnvironment 受保护环境
     * @param targetEsn 目标节点
     * @return 连接状态
     */
    public static String getLinkStatusAdaptMultiCluster(ProtectedEnvironment protectedEnvironment, String targetEsn) {
        if (targetEsn == null) {
            return getLinkStatusAdaptMultiCluster(protectedEnvironment);
        }
        return getLinkStatusByTargetEsn(protectedEnvironment
                .getExtendInfoByKey(ResourceExtendInfoConstants.CONNECTION_RESULT_KEY), targetEsn)
                .orElse(protectedEnvironment.getLinkStatus());
    }

    /**
     * 查询agent与目标esn的连通性结果
     *
     * @param connectionResultStr agent 上报的连通结果
     * @param targetEsn 目标esn
     * @return 连通结果
     */
    public static Optional<String> getLinkStatusByTargetEsn(String connectionResultStr, String targetEsn) {
        if (VerifyUtil.isEmpty(connectionResultStr)) {
            log.error("get env link status by ext info failed!");
            return Optional.empty();
        }
        try {
            Map<String, EnvironmentConnectionResult> connectionResult =
                    JsonUtil.read(connectionResultStr, new TypeReference<Map<String, EnvironmentConnectionResult>>() {
                    });
            EnvironmentConnectionResult connectionResultOfLocal = connectionResult.get(targetEsn);
            if (!VerifyUtil.isEmpty(connectionResultOfLocal)
                    && !VerifyUtil.isEmpty(connectionResultOfLocal.getLinkStatus())) {
                return Optional.of(String.valueOf(connectionResultOfLocal.getLinkStatus()));
            } else {
                return Optional.empty();
            }
        } catch (DataMoverCheckedException e) {
            return Optional.empty();
        }
    }

    /**
     * 适配多集群场景，判断单个节点对环境的连通状态是否是ONLINE
     *
     * @param protectedEnvironment 受保护环境
     * @return 连通状态是否是ONLINE
     */
    public static boolean isOnlineAdaptMultiCluster(ProtectedEnvironment protectedEnvironment) {
        return Objects.equals(LinkStatusEnum.ONLINE.getStatus().toString(),
            getLinkStatusAdaptMultiCluster(protectedEnvironment));
    }

    /**
     * 适配多集群场景，判断单个节点对环境的连通状态是否是ONLINE
     *
     * @param targetEnv 受保护环境
     * @return 连通状态是否是ONLINE
     */
    public static boolean isOnlineAdaptMultiCluster(TaskEnvironment targetEnv) {
        ProtectedEnvironment protectedEnvironment = BeanTools.copy(targetEnv, ProtectedEnvironment::new);
        return Objects.equals(LinkStatusEnum.ONLINE.getStatus().toString(),
            getLinkStatusAdaptMultiCluster(protectedEnvironment));
    }
}
