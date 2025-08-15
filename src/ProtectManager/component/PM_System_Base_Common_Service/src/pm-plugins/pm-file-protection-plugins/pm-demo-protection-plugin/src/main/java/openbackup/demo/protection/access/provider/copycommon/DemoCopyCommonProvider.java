/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2023-2023. All rights reserved.
 */

package openbackup.demo.protection.access.provider.copycommon;

import openbackup.data.protection.access.provider.sdk.copy.CopyCommonInterceptor;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.dee.model.CopyCatalogsRequest;
import openbackup.system.base.sdk.resource.model.ResourceEntity;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import lombok.extern.slf4j.Slf4j;

import org.springframework.stereotype.Component;

import java.util.Objects;

/**
 * 功能描述
 *
 * @author s30036254
 * @since 2023-05-10
 */
@Slf4j
@Component
public class DemoCopyCommonProvider implements CopyCommonInterceptor {
    /**
     * detect object applicable
     *
     * @param subType subType
     * @return detect result
     */
    @Override
    public boolean applicable(String subType) {
        return Objects.nonNull(subType) && Objects.equals(subType, ResourceSubTypeEnum.FILESET.getType());
    }

    /**
     * 浏览副本中文件和目录信息 构造request
     *
     * @param copy 副本
     * @param catalogsRequest 副本相关的信息
     */
    @Override
    public void buildCatalogsRequest(Copy copy, CopyCatalogsRequest catalogsRequest) {
        // 设置文件集副本资源平台信息
        ResourceEntity tmpRes = JSONObject.fromObject(copy.getResourceProperties()).toBean(ResourceEntity.class);
        String osType = tmpRes.getEnvironmentOsType();
        catalogsRequest.getCopyInfo().setResourcePlatform(osType);
        log.info("fileSet copyId is {},osType is {}", copy.getUuid(), osType);
    }
}
