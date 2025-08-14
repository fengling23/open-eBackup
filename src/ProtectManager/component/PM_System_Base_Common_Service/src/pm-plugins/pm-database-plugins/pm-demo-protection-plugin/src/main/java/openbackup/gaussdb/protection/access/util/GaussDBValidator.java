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
package openbackup.demodb.protection.access.util;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.demodb.protection.access.constant.DemoDBConstant;
import openbackup.demodb.protection.access.constant.DemoDBErrorCode;
import openbackup.system.base.common.exception.LegoCheckedException;

import java.util.List;

/**
 * 功能描述: 校验 DemoDb各种参数的基本格式等信息
 *
 */
@Slf4j
public class DemoDBValidator {
    /**
     * 检查已经接入的 DemoDb cluster是否已经超过规格
     *
     * @param existingEnvironments 已接入的DemoDb环境列表
     */
    public static void checkDemoDbCount(List<ProtectedEnvironment> existingEnvironments) {
        if (existingEnvironments.size() >= DemoDBConstant.DEMODB_CLUSTER_MAX_COUNT) {
            throw new LegoCheckedException(DemoDBErrorCode.DEMODB_RESOURCE_REACHED_THE_UPPER_LIMIT,
                new String[] {String.valueOf(DemoDBConstant.DEMODB_CLUSTER_MAX_COUNT)});
        }
    }
}