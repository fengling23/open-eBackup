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
package openbackup.virtualdemo.protection.access.util;

import openbackup.access.framework.resource.util.EnvironmentParamCheckUtil;
import openbackup.virtualdemo.protection.access.constant.VirtualdemoConstant;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.constants.LegoNumberConstant;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.validator.constants.RegexpConstants;

import lombok.extern.slf4j.Slf4j;

import org.apache.commons.lang3.StringUtils;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * virtualdemo工具类
 *
 */
@Slf4j
public class VirtualdemoUtil {
    /**
     * 检查endpoint合法性
     *
     * @param endpoint endpoint
     */
    public static void checkEndpoint(String endpoint) {
    }

    /**
     * 检查端口合法性
     *
     * @param port 端口
     */
    public static void checkPort(int port) {
    }

    /**
     * 检查环境名称
     *
     * @param name 环境名称
     */
    public static void verifyEnvName(String name) {
        EnvironmentParamCheckUtil.checkEnvironmentNameEmpty(name);
        EnvironmentParamCheckUtil.checkEnvironmentNamePattern(name);
    }
}
