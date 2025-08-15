/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.service;

import com.huawei.oceanprotect.host.protection.access.provider.template.dto.FilesetTemplate;

import openbackup.data.protection.access.provider.sdk.base.PageListResponse;
import openbackup.system.base.common.constants.TokenBo;

/**
 * 文件集模板增删改查接口定义
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-12
 */
public interface FilesetTemplateService {
    /**
     * 创建文件集模板
     *
     * @param filesetTemplate 文件集模板对象
     * @return fileset template uuid list
     */
    String create(FilesetTemplate filesetTemplate);

    /**
     * 修改文件集模板
     *
     * @param filesetTemplate 文件集模板对象
     */
    void update(FilesetTemplate filesetTemplate);

    /**
     * 删除文件集模板
     *
     * @param templateId 文件集模板Id
     */
    void delete(String templateId);


    /**
     * 查询指定文件集模板
     *
     * @param templateId 文件集模板Id
     * @return 文件集模板
     */
    FilesetTemplate queryFilesetTemplateById(String templateId);

    /**
     * 查询用户下指定文件集模板
     *
     * @param templateId 文件集模板Id
     * @param userBo 用户信息
     * @return 文件集模板
     */
    FilesetTemplate queryFilesetTemplateById(String templateId, TokenBo.UserBo userBo);

    /**
     * 分页查询文件集模板列表
     *
     * @param pageNo 起始页
     * @param pageSize 分页大小
     * @param conditionsStr 筛选条件
     * @param orders 排序字段列表
     * @return 文件集模板列表
     */
    PageListResponse<FilesetTemplate> list(int pageNo, int pageSize, String conditionsStr, String orders);
}
