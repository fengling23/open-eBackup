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
package openbackup.data.access.framework.restore.dto;

import com.fasterxml.jackson.annotation.JsonProperty;

import lombok.Data;
import openbackup.data.protection.access.provider.sdk.restore.RestoreTarget;
import openbackup.data.protection.access.provider.sdk.restore.Source;
import openbackup.system.base.sdk.resource.model.Filter;

import java.util.List;
import java.util.Map;

import javax.validation.constraints.Max;
import javax.validation.constraints.Min;

/**
 * Restore Object
 *
 */
@Data
public class RestoreRequestDto {
    @JsonProperty("request_id")
    private String requestId;

    // 副本Id
    @JsonProperty("copy_id")
    private String copyId;

    // 副本所对应保护对象的类型，如Oracle
    @JsonProperty("object_type")
    private String objectType;

    // 恢复位置，原位置还是新位置
    @JsonProperty("restore_location")
    private String restoreLocation;

    // 恢复的类型，普通恢复/及时恢复
    @JsonProperty("restore_type")
    private String restoreType;

    private List<Filter> filters;

    // 恢复参数
    @JsonProperty("ext_parameters")
    private Map<String, String> parameters;

    // 恢复对象
    @JsonProperty("restore_objects")
    private List<String> restoreObjects;

    // 恢复目标
    @JsonProperty("target")
    private RestoreTarget target;

    /**
     * 数据源信息
     */
    @JsonProperty("source")
    private Source source;

    /**
     * 优先级参数
     */
    @Min(value = 0, message = "Priority must be at least 0")
    @Max(value = 9998, message = "Priority must be at most 9998")
    @JsonProperty("priority")
    private Integer priority;
}
