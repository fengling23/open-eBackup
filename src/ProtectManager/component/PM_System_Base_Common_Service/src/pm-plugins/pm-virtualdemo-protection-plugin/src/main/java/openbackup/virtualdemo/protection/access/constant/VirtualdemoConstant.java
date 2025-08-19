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
package openbackup.virtualdemo.protection.access.constant;

/**
 * 插件常量
 *
 */
public class VirtualdemoConstant {
    /**
     * 单机
     */
    public static final String SINGLE = "1";

    /**
     * 端口号最大值
     */
    public static final int MAX_PORT = 65535;

    /**
     * 证书最大1MB
     */
    public static final int CERT_MAX_BYTE_SIZE;

    /**
     * 吊销列表最大5KB
     */
    public static final int CRL_MAX_BYTE_SIZE;

    /**
     * 查询资源分页大小
     */
    public static final int PAGE_SIZE = 200;

    /**
     * -1
     */
    public static final int NEGATIVE_ONE = -1;

    /**
     * 1
     */
    public static final int ONE = 1;

    /**
     * 0
     */
    public static final int ZERO = 0;

    /**
     * 域名最大长度
     */
    public static final int VIRTUAL_DEMO_DOMAINNAME_MAX_LENGTH;

    /**
     * 环境中注册最大数量上限
     */
    public static final int VIRTUAL_DEMO_MAX_COUNT;

    /**
     * 资源扫描频率 默认1小时
     */
    public static final int SCAN_INTERVAL_DEFAULT = 3600;

    /**
     * 框架 environment 中 dependencies 的 agent 名称
     */
    public static final String AGENTS = "agents";

    /**
     *  endpoint
     */
    public static final String ENDPOINT = "endpoint";

    /**
     * Agent 返回的成功错误码
     */
    public static final String SUCCESS = "0";

    /**
     * 是否是树形结构
     */
    public static final String IS_TREE = "isTree";

    /**
     * 扫描时的资源类型key
     */
    public static final String RESOURCE_TYPE_KEY = "resourceType";

    /**
     * 扫描时的marker标记key
     */
    public static final String SCAN_MARKER_KEY = "marker";

    /**
     * 扫描时的资源类型
     */
    public static final String RES_TYPE_VIRTUAL_DEMO_VM = "VirtualDemoVm";

    /**
     * 环境资源子类型key
     */
    public static final String SUBTYPE = "subType";

    /**
     * 备份下发的是否全部磁盘参数key
     */
    public static final String ALL_DISK = "all_disk";

    static {
        VIRTUAL_DEMO_DOMAINNAME_MAX_LENGTH = 128;
        CERT_MAX_BYTE_SIZE = 1024 * 1024;
        CRL_MAX_BYTE_SIZE = 5 * 1024;
        VIRTUAL_DEMO_MAX_COUNT = 8;
    }
}
