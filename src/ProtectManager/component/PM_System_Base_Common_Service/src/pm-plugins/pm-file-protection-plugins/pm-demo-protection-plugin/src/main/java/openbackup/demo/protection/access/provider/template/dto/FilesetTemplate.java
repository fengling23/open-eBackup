/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.dto;

import com.baomidou.mybatisplus.annotation.TableField;

import lombok.Data;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.validator.constants.RegexpConstants;

import java.util.List;
import java.util.stream.Collectors;

import javax.validation.Valid;
import javax.validation.constraints.NotBlank;
import javax.validation.constraints.NotNull;
import javax.validation.constraints.Pattern;
import javax.validation.constraints.Size;

/**
 * 文件集模板对象
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-05-25
 */
@Data
public class FilesetTemplate {
    /**
     * 模板的uuid
     */
    private String uuid;

    /**
     * 文件集模板所属的用户
     */
    private String userId;

    /**
     * 模板名称
     */
    @NotBlank
    @Pattern(regexp = RegexpConstants.NAME_STR)
    @Size(min = 1, max = 32, message = "The length of fileset template name is 1-32.")
    private String name;

    /**
     * 模板对应操作系统类型
     */
    @NotBlank
    @Size(min = 1, max = 16, message = "The length of fileset template osType is 1-16.")
    private String osType;

    /**
     * 保护的目录或文件列表
     */
    @NotNull
    @Size(min = 1, max = 64, message = "The length of files is 1-64.")
    @TableField(exist = false)
    private List<String> files;

    /**
     * 过滤规则
     */
    @Size(min = 0, max = 2, message = "The length of files is 1-2.")
    @Valid
    private List<Filter> filters;

    /**
     * 相关联的文件集资源数
     */
    private int associatedFilesetsNum;

    /**
     * convert to taskResourceFilter
     *
     * @param paths paths
     * @return TaskResourceFilter
     * @throws LegoCheckedException LegoCheckedException
     */
    public static List<TaskResource> convertToTaskResources(List<String> paths) throws LegoCheckedException {
        return paths.stream().map(FilesetTemplate::convertToTaskResource).collect(Collectors.toList());
    }

    private static TaskResource convertToTaskResource(String path) throws LegoCheckedException {
        TaskResource taskResource = new TaskResource();
        taskResource.setName(path);
        return taskResource;
    }
}
