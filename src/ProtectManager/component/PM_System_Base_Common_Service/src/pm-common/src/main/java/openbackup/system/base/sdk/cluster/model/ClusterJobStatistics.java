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
package openbackup.system.base.sdk.cluster.model;

import lombok.Getter;
import lombok.Setter;

/**
 * 目标集群任务数量统计查询数据返回模型
 *
 */
@Getter
@Setter
public class ClusterJobStatistics {
    /**
     * 备份失败数量
     */
    private long backupFailCount;

    /**
     * 备份运行中数量
     */
    private long backupRunningCount;

    /**
     * 复制失败数量
     */
    private long replicationFailCount;

    /**
     * 复制运行中数量
     */
    private long replicationRunningCount;

    /**
     * 归档失败数量
     */
    private long archiveFailCount;

    /**
     * 归档运行中数量
     */
    private long archiveRunningCount;
}
