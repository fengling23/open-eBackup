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
package openbackup.data.protection.access.provider.sdk.base.v2;

import com.fasterxml.jackson.annotation.JsonProperty;

import lombok.Getter;
import lombok.Setter;
import openbackup.data.protection.access.provider.sdk.enums.ClientProtocolTypeEnum;

/**
 * 数据布局
 *
 */
@Getter
@Setter
public class BaseDataLayout {
    // 客户端协议类型, 默认使用IP协议
    @JsonProperty("clientProtocolType")
    private Integer clientProtocolType = ClientProtocolTypeEnum.IP.getClientProtocolType();

    // windows任务使用
    @JsonProperty("characterSet")
    private Integer characterSet = 0;

    // 是否开启源标端去重
    @JsonProperty("srcDeduption")
    private boolean isSrcDeduption = Boolean.FALSE;

    public boolean isSrcDeduption() {
        return this.isSrcDeduption;
    }

    public void setSrcDeduption(boolean isSrcDeduption) {
        this.isSrcDeduption = isSrcDeduption;
    }
}
