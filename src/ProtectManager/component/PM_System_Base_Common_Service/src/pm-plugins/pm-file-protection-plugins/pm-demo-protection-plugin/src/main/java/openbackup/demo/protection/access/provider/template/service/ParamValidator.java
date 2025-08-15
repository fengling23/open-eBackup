/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.service;

import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILEPATH_MAX_LENGTH;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILES_MAX_SIZE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILTER_VALUES_MAX_SIZE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_QUERY_KEY_NAME;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_QUERY_KEY_OS_TYPE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_RESOURCE_SET_ID;
import static com.huawei.oceanprotect.host.protection.access.provider.enums.HostErrorCode.OS_TYPE_MISMATCH;

import com.huawei.oceanprotect.host.protection.access.provider.enums.HostErrorCode;
import com.huawei.oceanprotect.host.protection.access.provider.enums.TemplateOsType;
import com.huawei.oceanprotect.host.protection.access.provider.template.dto.Filter;

import com.google.common.collect.Sets;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.access.framework.core.common.enums.v2.filter.FilterConditionEnum;
import openbackup.data.access.framework.core.common.enums.v2.filter.FilterModeEnum;
import openbackup.data.access.framework.core.common.enums.v2.filter.FilterTypeEnum;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.constants.ErrorCodeConstant;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.ValidateUtil;
import openbackup.system.base.common.validator.constants.RegexpConstants;
import openbackup.system.base.util.IdUtil;

import org.apache.commons.lang3.StringUtils;
import org.springframework.util.CollectionUtils;

import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.regex.Pattern;

/**
 * 文件集模板参数校验
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-05-25
 */
@Slf4j
public class ParamValidator {
    /**
     * windows系统路径匹配规则
     */
    public static final Pattern WIN_PATH_PATTERN = Pattern.compile(
        "([A-z]:(\\\\([^\\\\/:*?\"<>|\\n]{1,2048}))+$)|([A-z]:\\\\$)");

    /**
     * windows系统路径匹配规则,支持通配符*
     */
    public static final Pattern WIN_PATH_PATTERN_FILTER = Pattern.compile(
        "([A-z]:(\\\\([^\\\\/:?\"<>|\\n]{1,2048}))+$)|([A-z]:\\\\$)");

    /**
     * linux系统路径匹配规则
     */
    public static final Pattern LINUX_PATH_PATTERN = Pattern.compile("^(\\/[^\\/]{1,2048})+$|^\\/$");

    private static final String PARAM_ERROR_LOG = "query param error";

    private static final Set<String> FILTER_TYPE_SET = Sets.newHashSet(FilterTypeEnum.FILE.getType(),
        FilterTypeEnum.DIR.getType());

    private static final Set<String> FILTER_MODE_SET = Sets.newHashSet(FilterModeEnum.INCLUDE.getMode(),
        FilterModeEnum.EXCLUDE.getMode());

    private ParamValidator() {
    }

    /**
     * 校验操作系统类型
     *
     * @param osType 操作系统类型
     */
    public static void validateFileSetOsType(String osType) {
        if (StringUtils.isBlank(osType) || TemplateOsType.convertOsType(osType) == null) {
            throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, "The osType is not illegal.");
        }
    }

    /**
     * 校验保护的目录或文件列表根据操作系统类型
     *
     * @param files 保护的目录或文件列表
     * @param osType 操作系统类型
     */
    public static void validateFileSetPaths(List<String> files, String osType) {
        validPathSize(files);
        files.forEach(filePath -> checkFilePath(filePath, osType));
    }

    /**
     *  校验保护的目录数量
     *
     * @param files 保护的目录或文件列表
     */
    public static void validPathSize(List<String> files) {
        if (CollectionUtils.isEmpty(files)) {
            throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, "The file path list is not illegal.");
        }
        if (files.size() > FILES_MAX_SIZE) {
            log.error("The number of files exceeds the limit. size: {}", files.size());
            throw new LegoCheckedException(CommonErrorCode.NUMBER_LIMIT, new String[] {String.valueOf(FILES_MAX_SIZE)},
                "The number of files exceeds the limit.");
        }
    }

    /**
     * 校验过滤规则
     *
     * @param filters 过滤规则
     * @param osType 操作系统类型
     */
    public static void validateFileSetFilters(List<Filter> filters, String osType) {
        if (CollectionUtils.isEmpty(filters)) {
            return;
        }
        int totalFilterValues = 0;
        for (Filter filter : filters) {
            totalFilterValues += CollectionUtils.isEmpty(filter.getValues()) ? 0 : filter.getValues().size();
            if (isFiltersIllegal(filter, osType)) {
                throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, "filter error");
            }
        }
        log.info("The total number of files and directories filtered by the fileset template is {}", totalFilterValues);
        if (totalFilterValues > FILTER_VALUES_MAX_SIZE) {
            throw new LegoCheckedException(CommonErrorCode.NUMBER_LIMIT, new String[] {
                String.valueOf(FILTER_VALUES_MAX_SIZE)
            }, "The number of filter values exceeds the limit.");
        }
    }

    private static boolean isFiltersIllegal(Filter filter, String osType) {
        if (!filter.getFilterBy().equals(FilterConditionEnum.NAME.getCondition())) {
            return true;
        }
        if (!FILTER_TYPE_SET.contains(filter.getType())) {
            return true;
        }
        if (!FILTER_MODE_SET.contains(filter.getMode())) {
            return true;
        }
        List<String> filterValues = filter.getValues();
        filterValues.forEach(filePath -> checkFilterPath(filePath, osType));
        return false;
    }

    /**
     * 查询筛选条件参数校验
     *
     * @param conditions 条件
     */
    public static void checkQueryCondition(Map<String, Object> conditions) {
        if (Objects.isNull(conditions)) {
            return;
        }
        for (Map.Entry<String, Object> entry : conditions.entrySet()) {
            String conditionType = entry.getKey();
            checkSingleCondition(entry.getValue(), conditionType);
        }
    }

    /**
     * 主机操作系统与文件集模板系统一致性校验
     *
     * @param templateName 文件集模板名
     * @param templateOsTypeStr 模板osType
     * @param hostName 主机名
     * @param hostOsTypeStr 主机osType
     */
    public static void checkOsTypeConform(String templateName, String templateOsTypeStr, String hostName,
        String hostOsTypeStr) {
        if (!templateOsTypeStr.equals(hostOsTypeStr)) {
            throw new LegoCheckedException(OS_TYPE_MISMATCH.getCode(), new String[] {templateName, hostName},
                "os type mismatch");
        }
    }

    private static void checkSingleCondition(Object conditionValue, String conditionType) {
        switch (conditionType) {
            case TEMPLATE_QUERY_KEY_NAME:
                if (!(conditionValue instanceof String) || !ValidateUtil.match(RegexpConstants.NAME_STR,
                    (String) conditionValue)) {
                    throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, PARAM_ERROR_LOG);
                }
                break;
            case TEMPLATE_QUERY_KEY_OS_TYPE:
                List<String> osTypeParams = JSONArray.toCollection(JSONArray.fromObject(conditionValue), String.class);
                TemplateOsType.checkOsTypes(osTypeParams);
                break;
            case TEMPLATE_RESOURCE_SET_ID:
                if (!IdUtil.isUUID((String) conditionValue)) {
                    throw new LegoCheckedException(ErrorCodeConstant.ERR_PARAM, "resource set id incorrect");
                }
                break;
            default:
                throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, PARAM_ERROR_LOG);
        }
    }

    private static void checkFilePath(String filePath, String osType) {
        validFilePath(filePath, osType, WIN_PATH_PATTERN);
    }

    private static void validFilePath(String filePath, String osType, Pattern winPathPattern) {
        if (StringUtils.isBlank(filePath) || filePath.length() > FILEPATH_MAX_LENGTH) {
            throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, "The file path is too long.");
        }
        if (!((TemplateOsType.convertOsType(osType) == TemplateOsType.WINDOWS && winPathPattern.matcher(filePath)
            .find()) || (TemplateOsType.convertOsType(osType) != TemplateOsType.WINDOWS && LINUX_PATH_PATTERN.matcher(
            filePath).find()))) {
            throw new LegoCheckedException(HostErrorCode.FILE_PATH_FORMAT_MISMATCH.getCode(),
                "The file path format is mismatch.");
        }
    }

    private static void checkFilterPath(String filePath, String osType) {
        // 过滤路径支持通配符*
        validFilePath(filePath, osType, WIN_PATH_PATTERN_FILTER);
    }
}