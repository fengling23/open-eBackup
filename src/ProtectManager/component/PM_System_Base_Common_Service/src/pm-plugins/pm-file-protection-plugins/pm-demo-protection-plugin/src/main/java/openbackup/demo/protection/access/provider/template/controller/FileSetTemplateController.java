/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.controller;

import com.huawei.oceanprotect.host.protection.access.provider.template.dto.FilesetTemplate;
import com.huawei.oceanprotect.host.protection.access.provider.template.service.FilesetTemplateService;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.base.PageListResponse;
import openbackup.system.base.common.constants.AuthOperationEnum;
import openbackup.system.base.common.constants.Constants;
import openbackup.system.base.common.constants.IsmNumberConstant;
import openbackup.system.base.sdk.common.model.UuidObject;
import openbackup.system.base.sdk.user.enums.OperationTypeEnum;
import openbackup.system.base.sdk.user.enums.ResourceSetTypeEnum;
import openbackup.system.base.security.exterattack.ExterAttack;
import openbackup.system.base.security.journal.Logging;
import openbackup.system.base.security.permission.Permission;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import javax.validation.Valid;
import javax.validation.constraints.Max;
import javax.validation.constraints.Min;
import javax.validation.constraints.NotBlank;
import javax.validation.constraints.Size;

/**
 * /**
 * 文件集模板增删改查 REST API
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-05-12
 */
@RequestMapping("/v1/plugins/host/filesystem/filesets/templates")
@RestController
@Validated
@Slf4j
public class FileSetTemplateController {
    @Autowired
    private FilesetTemplateService filesetTemplateService;

    /**
     * 创建文件集模板 REST接口
     *
     * @param filesetTemplate 文件集模板对象
     * @return fileset template uuid list
     */
    @ExterAttack
    @PostMapping
    @Permission(roles = {Constants.Builtin.ROLE_SYS_ADMIN, Constants.Builtin.ROLE_DP_ADMIN},
        resourceSetType = ResourceSetTypeEnum.RESOURCE, operation = OperationTypeEnum.CREATE,
        authOperations = {AuthOperationEnum.MANAGE_RESOURCE})
    @Logging(name = "0x206403320037", target = "Resource", details = "$1.name")
    public UuidObject create(@RequestBody @Valid FilesetTemplate filesetTemplate) {
        String uuid = filesetTemplateService.create(filesetTemplate);
        return new UuidObject(uuid);
    }

    /**
     * 修改文件集模板 REST接口
     *
     * @param filesetTemplate 文件集模板对象
     */
    @ExterAttack
    @PutMapping
    @Permission(roles = {Constants.Builtin.ROLE_SYS_ADMIN, Constants.Builtin.ROLE_DP_ADMIN},
        resourceSetType = ResourceSetTypeEnum.RESOURCE, operation = OperationTypeEnum.MODIFY,
        target = "#filesetTemplate.uuid", authOperations = {AuthOperationEnum.MANAGE_RESOURCE})
    @Logging(name = "0x206403320038", target = "Resource", details = "$1.name")
    public void update(@RequestBody @Valid FilesetTemplate filesetTemplate) {
        filesetTemplateService.update(filesetTemplate);
    }

    /**
     * 删除文件集模板 REST接口
     *
     * @param templateId 文件集模板Id
     */
    @ExterAttack
    @DeleteMapping("/{templateId}")
    @Permission(roles = {Constants.Builtin.ROLE_SYS_ADMIN, Constants.Builtin.ROLE_DP_ADMIN},
        resourceSetType = ResourceSetTypeEnum.RESOURCE, operation = OperationTypeEnum.DELETE,
        target = "#templateId", authOperations = {AuthOperationEnum.MANAGE_RESOURCE})
    @Logging(name = "0x206403320039", target = "Resource", details = {"@load_template_name_get_name.call($1)"})
    public void delete(@NotBlank @Size(max = 36) @PathVariable("templateId") String templateId) {
        filesetTemplateService.delete(templateId);
    }

    /**
     * 查询指定文件集模板
     *
     * @param templateId 文件集模板Id
     * @return 文件集模板Id
     */
    @ExterAttack
    @GetMapping("/{templateId}")
    @Permission(roles = {Constants.Builtin.ROLE_SYS_ADMIN, Constants.Builtin.ROLE_DP_ADMIN},
        resourceSetType = ResourceSetTypeEnum.RESOURCE, operation = OperationTypeEnum.QUERY,
        target = "#templateId")
    public FilesetTemplate queryFilesetTemplateById(@PathVariable("templateId")
        @Size(max = 36) String templateId) {
        return filesetTemplateService.queryFilesetTemplateById(templateId);
    }

    /**
     * 分页查询文件集模板列表 REST接口
     *
     * @param pageNo 起始页
     * @param pageSize 分页大小
     * @param conditions 筛选条件  {"osType":["linux","unix"],"name":"dc"}
     * @param orders 排序字段列表
     * @return 文件集模板列表
     */
    @ExterAttack
    @GetMapping
    @Permission(roles = {Constants.Builtin.ROLE_SYS_ADMIN, Constants.Builtin.ROLE_DP_ADMIN}, enableCheckAuth = false)
    public PageListResponse<FilesetTemplate> list(
            @RequestParam(value = "pageNo", defaultValue = "1")
            @Min(1) @Max(Integer.MAX_VALUE) int pageNo,
            @RequestParam(value = "pageSize", defaultValue = "20")
            @Min(1) @Max(IsmNumberConstant.TWO_HUNDRED) int pageSize,
            @RequestParam(value = "conditions", required = false)
            @Size String conditions,
            @RequestParam(value = "orders", required = false)
        @Size String orders) {
        return filesetTemplateService.list(pageNo, pageSize, conditions, orders);
    }
}
