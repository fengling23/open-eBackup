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
package openbackup.system.base.sdk.cluster.request;

import lombok.Getter;
import lombok.Setter;
import openbackup.system.base.common.validator.constants.RegexpConstants;

import org.springframework.web.bind.annotation.ValueConstants;

import javax.validation.constraints.NotNull;
import javax.validation.constraints.Pattern;
import javax.validation.constraints.Size;

/**
 * CheckMemberClusterRequest
 *
 */
@Getter
@Setter
public class CheckMemberClusterRequest {
    // 主节点软件版本
    @Size(min = 1, max = 256)
    private String version;

    // 主节点部署形态
    @Size(min = 1, max = 20)
    private String deployType;

    // 主节点内部网络
    @NotNull(message = "The IP of primary infra cannot be null")
    @Pattern(regexp = RegexpConstants.IP_V4V6_ADDRESS, message = "Primary infra ip is invalid, not ipv4 or ipv6.")
    private String infraIp;

    // 主节点底座版本
    @Size(min = 1, max = 256)
    private String dmVersion = ValueConstants.DEFAULT_NONE;
}
