/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package openbackup.demo.protection.access.provider;

import static openbackup.demo.protection.access.provider.constant.HostConstant.FILESET_EXT_FILTERS;
import static openbackup.demo.protection.access.provider.constant.HostConstant.FILESET_EXT_PATHS;
import static openbackup.demo.protection.access.provider.constant.HostConstant.FILESET_EXT_TEMPLATE_ID;
import static openbackup.demo.protection.access.provider.constant.HostConstant.FILESET_EXT_TEMPLATE_NAME;
import static openbackup.demo.protection.access.provider.enums.HostErrorCode.FILESET_WHIT_THE_SAME_HOST_AND_TEMPLATE;
import static openbackup.system.base.common.constants.CommonErrorCode.RESOURCE_IS_NOT_EXIST;
import static openbackup.system.base.common.constants.CommonErrorCode.RESOURCE_LINK_STATUS_OFFLINE;

import openbackup.demo.protection.access.provider.constant.HostConstant;
import openbackup.demo.protection.access.provider.template.dto.FilesetTemplate;
import openbackup.demo.protection.access.provider.template.dto.Filter;
import openbackup.demo.protection.access.provider.template.service.FilesetTemplateService;
import openbackup.demo.protection.access.provider.template.service.ParamValidator;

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
        return Objects.nonNull(object) && Objects.equals(object.getSubType(), ResourceSubTypeEnum.FILESET_DEMO.getType());
    }

    @Override
    public boolean isSupportIndex() {
        // 文件集支持索引
        return true;
    }

    @Override
    public void beforeCreate(ProtectedResource resource) {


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


    @Override
    public boolean supplyDependency(ProtectedResource resource) {
        return true;
    }
}
