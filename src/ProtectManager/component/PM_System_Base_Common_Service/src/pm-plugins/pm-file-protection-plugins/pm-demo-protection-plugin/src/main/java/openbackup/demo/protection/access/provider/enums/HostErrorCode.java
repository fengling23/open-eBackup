/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.enums;

/**
 * 主机相关错误码枚举类
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-27
 */
public enum HostErrorCode {
    /**
     * 文件或目录格式错误
     */
    FILE_PATH_FORMAT_MISMATCH(1677747717),

    /**
     * 选择主机的OS与模板的OS不匹配
     */
    OS_TYPE_MISMATCH(1677747718),

    /**
     * 文件集模板正在被使用，不能删除
     */
    TEMPLATE_BEING_USED(1677747719),

    /**
     * 已经使用该文件集模板对改主机创建资源
     */
    FILESET_WHIT_THE_SAME_HOST_AND_TEMPLATE(1677747720),

    /**
     * 文件集备份策略中永久增量备份和增量备份不能互相修改
     */
    FILESET_SLA_BACK_UP_POLICY_CHANGED(1677931535);

    private final int code;

    HostErrorCode(int code) {
        this.code = code;
    }

    /**
     * 获取错误码
     *
     * @return 错误码
     */
    public int getCode() {
        return code;
    }
}
