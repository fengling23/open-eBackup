/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.dao;

import com.huawei.oceanprotect.host.protection.access.provider.template.dto.FilesetTemplatePo;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;

import org.springframework.stereotype.Component;

/**
 * Fileset Template Dao
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-13
 */
@Component
public interface FilesetTemplateDao extends BaseMapper<FilesetTemplatePo> {
}
