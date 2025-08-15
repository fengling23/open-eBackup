/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.enums;

import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.exception.LegoCheckedException;

import lombok.Getter;

import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * 文件集模板 OsType 枚举类
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-18
 */
public enum TemplateOsType {
    /**
     * Windows
     */
    WINDOWS("windows"),
    /**
     * Linux
     */
    LINUX("linux"),
    /**
     * Aix
     */
    AIX("aix"),
    /**
     * Solaris
     */
    SOLARIS("solaris");

    private static final Map<String, TemplateOsType> OS_TYPE_MAP = new HashMap<>();

    static {
        Arrays.stream(TemplateOsType.values())
            .forEach(optionType -> OS_TYPE_MAP.put(optionType.getName().toLowerCase(Locale.ENGLISH), optionType));
    }

    @Getter
    private final String name;

    TemplateOsType(String name) {
        this.name = name;
    }

    /**
     * osTypeStr
     *
     * @param osTypeStr OsType字符串
     * @return OsType
     */
    public static TemplateOsType convertOsType(String osTypeStr) {
        return OS_TYPE_MAP.get(osTypeStr.toLowerCase(Locale.ENGLISH));
    }

    /**
     * 校验osType列表
     *
     * @param osTypes OsType列表
     */
    public static void checkOsTypes(List<String> osTypes) {
        osTypes.forEach(osType -> {
            if (OS_TYPE_MAP.get(osType) == null) {
                throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, "osType " + osType + " is error");
            }
        });
    }
}
