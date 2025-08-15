/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.service;

import com.huawei.oceanprotect.host.protection.access.provider.template.dao.FilesetTemplateDao;
import com.huawei.oceanprotect.host.protection.access.provider.template.dto.FilesetTemplatePo;
import openbackup.system.base.common.log.OperationContextConfig;
import openbackup.system.base.common.log.OperationContextLoader;
import openbackup.system.base.security.callee.CalleeMethod;
import openbackup.system.base.security.callee.CalleeMethods;

import lombok.extern.slf4j.Slf4j;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.util.Arrays;
import java.util.stream.Collectors;

/**
 * 操作日志
 * 加载模板名称表达式
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-05-27
 */
@Slf4j
@Component
@CalleeMethods(name = "loadTemplateName")
public class LoadTemplateName implements OperationContextLoader {
    @Autowired
    FilesetTemplateDao filesetTemplateDao;

    @Override
    public Object load(OperationContextConfig config, Object value) {
        if (value instanceof String[]) {
            return Arrays.stream((String[]) value).map(this::getName).collect(Collectors.joining(","));
        }
        return value;
    }

    /**
     * 获取文件集模板Name
     *
     * @param templateId templateId
     * @return value
     */
    @CalleeMethod
    public String getName(String templateId) {
        FilesetTemplatePo filesetTemplate = filesetTemplateDao.selectById(templateId);
        return filesetTemplate == null ? "" : filesetTemplate.getName();
    }
}

