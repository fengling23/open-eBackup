/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider;

import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_FILTERS;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_PATHS;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_TEMPLATE_ID;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_TEMPLATE_NAME;
import static com.huawei.oceanprotect.host.protection.access.provider.enums.HostErrorCode.FILESET_WHIT_THE_SAME_HOST_AND_TEMPLATE;
import static openbackup.system.base.common.constants.CommonErrorCode.RESOURCE_IS_NOT_EXIST;
import static openbackup.system.base.common.constants.CommonErrorCode.RESOURCE_LINK_STATUS_OFFLINE;

import com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant;
import com.huawei.oceanprotect.host.protection.access.provider.template.dto.FilesetTemplate;
import com.huawei.oceanprotect.host.protection.access.provider.template.dto.Filter;
import com.huawei.oceanprotect.host.protection.access.provider.template.service.FilesetTemplateService;
import com.huawei.oceanprotect.host.protection.access.provider.template.service.ParamValidator;

import com.alibaba.fastjson.JSON;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.access.framework.core.common.util.EnvironmentLinkStatusHelper;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResourceFilter;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceProvider;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.sdk.resource.enums.LinkStatusEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Component;
import org.springframework.util.CollectionUtils;

import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.stream.Collectors;

/**
 * 文件集 Provider
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-12
 */
@Component
@Slf4j
public class DemoProvider implements ResourceProvider {
    // 空数组
    private static final String EMPTY_LIST_JSON = "[]";

    private final ResourceService resourceService;

    private final FilesetTemplateService filesetTemplateService;

    /**
     * 构造器注入
     *
     * @param resourceService resource数据库
     * @param filesetTemplateService filesetTemplateService
     */
    public DemoProvider(ResourceService resourceService, FilesetTemplateService filesetTemplateService) {
        this.resourceService = resourceService;
        this.filesetTemplateService = filesetTemplateService;
    }

    @Override
    public boolean applicable(ProtectedResource object) {
        return Objects.nonNull(object) && Objects.equals(object.getSubType(), ResourceSubTypeEnum.FILESET.getType());
    }

    @Override
    public boolean isSupportIndex() {
        // 文件集支持索引
        return true;
    }

    @Override
    public void beforeCreate(ProtectedResource resource) {
        ProtectedEnvironment environment = resource.getEnvironment();

        // 1.联通性检查
        checkConnect(environment);

        // 2. 创建文件集资源 （单独的文件集资源无上限）
        Map<String, String> extendInfo = resource.getExtendInfo();
        String templateId = extendInfo.get(FILESET_EXT_TEMPLATE_ID);
        beforeCreateFileSet(resource, templateId);
    }

    @Override
    public void beforeUpdate(ProtectedResource resource) {
        List<ProtectedResource> resources = resourceService.query(0, 1,
            Collections.singletonMap("uuid", resource.getUuid())).getRecords();
        if (resources.isEmpty()) {
            log.error("The resource(uuid: {}) to be updated does not exist.", resource.getUuid());
            throw new LegoCheckedException(RESOURCE_IS_NOT_EXIST, "The resource to be updated does not exist.");
        }
        beforeCreate(resource);
    }

    private void beforeCreateFileSet(ProtectedResource resource, String templateId) {
        resource.setPath(resource.getEnvironment().getEndpoint());
        if (StringUtils.isBlank(templateId)) {
            // 1. 不使用模板创建
            createWithOutTemplate(resource);
        } else {
            // 2. 使用文件集模板创建
            createWithTemplate(resource, templateId);
        }
    }

    private void createWithOutTemplate(ProtectedResource resource) {
        // 1. 路径校验
        Map<String, String> extendInfo = resource.getExtendInfo();
        // 未开启操作系统备份，目录必选，需要检查路径
        // 开启操作系统备份，目录可选，目录不为空时检查路径
        boolean isOsBackup = Boolean.parseBoolean(
            extendInfo.getOrDefault(HostConstant.OS_BACKUP_SWITCH, String.valueOf(false)));
        String pathsStr = extendInfo.get(FILESET_EXT_PATHS);
        if (!isOsBackup || (StringUtils.isNotEmpty(pathsStr) && !StringUtils.equals(EMPTY_LIST_JSON, pathsStr))) {
            List<TaskResource> pathList = JSONArray.fromObject(pathsStr).toBean(TaskResource.class);
            List<String> paths = pathList.stream().map(TaskResource::getName).collect(Collectors.toList());
            ParamValidator.validateFileSetPaths(paths, resource.getEnvironment().getOsType());
        }

        // 2. 过滤规则校验
        String filtersStr = extendInfo.get(FILESET_EXT_FILTERS);
        List<TaskResourceFilter> filterList = JSON.parseArray(filtersStr, TaskResourceFilter.class);
        List<Filter> filters = filterList.stream()
            .map(Filter::convertFromTaskResourceFilter)
            .collect(Collectors.toList());
        ParamValidator.validateFileSetFilters(filters, resource.getEnvironment().getOsType());

        // 3. 更新templateId、templateName（场景: 模板创建 =》无模板）
        extendInfo.put(FILESET_EXT_TEMPLATE_ID, "");
        extendInfo.put(FILESET_EXT_TEMPLATE_NAME, "");
        resource.setExtendInfo(extendInfo);
    }

    private void createWithTemplate(ProtectedResource resource, String templateId) {
        // 1. 文件集模板查询
        FilesetTemplate filesetTemplate = filesetTemplateService.queryFilesetTemplateById(templateId, null);
        if (filesetTemplate == null) {
            throw new LegoCheckedException(CommonErrorCode.OBJ_NOT_EXIST, "template not exist.");
        }

        // 2. 同一主机不能使用同一模板多次创建
        checkRepeatedWhitSameTemplate(resource, templateId, filesetTemplate.getName());

        // 3. 校验文件集模板osType与主机一致
        ParamValidator.checkOsTypeConform(filesetTemplate.getName(), filesetTemplate.getOsType(),
            resource.getEnvironment().getName(), resource.getEnvironment().getOsType());

        // 4. 使用模板设置文件集资源属性
        setResourceWithTemplate(resource, filesetTemplate);
    }

    private void checkRepeatedWhitSameTemplate(ProtectedResource resource, String templateId, String templateName) {
        Map<String, Object> conditions = new HashMap<>();
        conditions.put("rootUuid", resource.getRootUuid());
        conditions.put(FILESET_EXT_TEMPLATE_ID, templateId);
        List<ProtectedResource> resources = resourceService.query(0, 1, conditions).getRecords();
        // 此主机有相同templateId的资源，且不是自身，则抛错
        if (!CollectionUtils.isEmpty(resources)) {
            boolean isRepeated = resources.size() > 1 || (resources.size() == 1 && !resources.get(0)
                .getUuid()
                .equals(resource.getUuid()));
            if (isRepeated) {
                throw new LegoCheckedException(FILESET_WHIT_THE_SAME_HOST_AND_TEMPLATE.getCode(),
                    new String[] {templateName, resource.getEnvironment().getName()}, "resource repeated");
            }
        }
    }

    private void setResourceWithTemplate(ProtectedResource resource, FilesetTemplate filesetTemplate) {
        // 根据模板信息设置扩展属性
        resource.setExtendInfo(updateResourceExtWithTemplate(resource, filesetTemplate));
    }

    private Map<String, String> updateResourceExtWithTemplate(ProtectedResource resource,
        FilesetTemplate filesetTemplate) {
        Map<String, String> extendInfo = resource.getExtendInfo();
        // 1. 设置模板名称
        extendInfo.put(FILESET_EXT_TEMPLATE_NAME, filesetTemplate.getName());

        // 2. 设置路径
        List<TaskResource> taskResources = FilesetTemplate.convertToTaskResources(filesetTemplate.getFiles());
        extendInfo.put(FILESET_EXT_PATHS, JSON.toJSONString(taskResources));

        // 3. 设置过滤规则
        List<TaskResourceFilter> taskResourceFilters = Filter.convertToTaskResourceFilters(
            filesetTemplate.getFilters());
        extendInfo.put(FILESET_EXT_FILTERS, JSON.toJSONString(taskResourceFilters));
        return extendInfo;
    }

    private void checkConnect(ProtectedEnvironment environment) {
        if (!LinkStatusEnum.ONLINE.getStatus().toString()
                .equals(EnvironmentLinkStatusHelper.getLinkStatusAdaptMultiCluster(environment))) {
            log.error("The environment is offline or no agents with the Env.");
            throw new LegoCheckedException(RESOURCE_LINK_STATUS_OFFLINE,
                "The environment is offline or no agents with the Env.");
        }
    }

    @Override
    public boolean supplyDependency(ProtectedResource resource) {
        return true;
    }
}
