/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.dto;

import openbackup.data.protection.access.provider.sdk.base.v2.TaskResourceFilter;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.exception.LegoCheckedException;

import lombok.Data;

import org.apache.commons.beanutils.BeanUtils;

import java.lang.reflect.InvocationTargetException;
import java.util.List;
import java.util.stream.Collectors;

import javax.validation.constraints.NotNull;
import javax.validation.constraints.Size;

/**
 * 文件集过滤规则 dto
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-12
 */
@Data
public class Filter {
    /**
     * 根据什么进行过滤，取值：Name-名称
     */
    @NotNull
    private String filterBy;

    /**
     * 过滤的资源类型，取值：File-文件；Dir-目录
     */
    @NotNull
    private String type;

    /**
     * 过滤类型：INCLUDE-包含；EXCLUDE-排除
     */
    @NotNull
    private String mode;

    /**
     * 过滤规则：如模糊匹配、全匹配、正则表达式等。Fuzzy-模糊匹配；Exact-精确匹配；Regex-正则表达式
     */
    private String rule;

    /**
     * 过滤的具体内容
     */
    @Size(min = 1, max = 32)
    private List<String> values;

    /**
     * convert to TaskResourceFilter
     *
     * @param taskResourceFilter taskResourceFilter
     * @return Filter
     * @throws LegoCheckedException LegoCheckedException
     */
    public static Filter convertFromTaskResourceFilter(TaskResourceFilter taskResourceFilter)
        throws LegoCheckedException {
        Filter target = new Filter();
        try {
            BeanUtils.copyProperties(target, taskResourceFilter);
        } catch (IllegalAccessException | InvocationTargetException e) {
            throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, "filter format is error");
        }
        return target;
    }

    /**
     * convert to TaskResourceFilter
     *
     * @param filters filters
     * @return TaskResourceFilter
     * @throws LegoCheckedException LegoCheckedException
     */
    public static List<TaskResourceFilter> convertToTaskResourceFilters(List<Filter> filters)
        throws LegoCheckedException {
        return filters.stream().map(Filter::convertToTaskResourceFilter).collect(Collectors.toList());
    }

    private static TaskResourceFilter convertToTaskResourceFilter(Filter filter) throws LegoCheckedException {
        TaskResourceFilter taskResourceFilter = new TaskResourceFilter();
        try {
            BeanUtils.copyProperties(taskResourceFilter, filter);
        } catch (IllegalAccessException | InvocationTargetException e) {
            throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM, "filter format is error");
        }
        return taskResourceFilter;
    }
}
