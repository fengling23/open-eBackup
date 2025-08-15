/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.dto;

import static com.baomidou.mybatisplus.annotation.IdType.INPUT;

import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;
import openbackup.system.base.common.typehandler.TimestampTypeHandler;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.JSONObject;

import org.springframework.beans.BeanUtils;

import java.sql.Timestamp;

/**
 * 文件集模板数据库对象
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-28
 */
@Data
@TableName(value = FilesetTemplatePo.TABLE_NAME, autoResultMap = true)
public class FilesetTemplatePo {
    /**
     * table name
     */
    public static final String TABLE_NAME = "HOST_FILESET_TEMPLATES";

    /**
     * 模板的uuid
     */
    @TableId(type = INPUT)
    private String uuid;

    /**
     * 文件集模板所属的用户
     */
    private String userId;

    /**
     * 模板名称
     */
    private String name;

    /**
     * 模板对应操作系统类型
     */
    private String osType;

    /**
     * 保护的目录或文件列表
     */
    private String files;

    /**
     * 过滤规则
     */
    private String filters;

    /**
     * 模板模板创建时间
     */
    @TableField(typeHandler = TimestampTypeHandler.class)
    private Timestamp createTime;

    /**
     * 模板模板修改时间
     */
    @TableField(typeHandler = TimestampTypeHandler.class)
    private Timestamp updateTime;

    /**
     * 数据库对象转换为文件集模板对象
     *
     * @param source 文件集模板数据库对象
     * @return 文件集模板对象
     */
    public static FilesetTemplate toFilesetTemplate(FilesetTemplatePo source) {
        FilesetTemplate target = new FilesetTemplate();
        BeanUtils.copyProperties(source, target);
        target.setFiles(JSONArray.toCollection(JSONArray.fromObject(source.getFiles()), String.class));
        target.setFilters(JSONArray.toCollection(JSONArray.fromObject(source.getFilters()), Filter.class));
        return target;
    }

    /**
     * 转换为文件集模板数据库对象
     *
     * @param source 文件集模板对象
     * @return FilesetTemplatePo文件集模板数据库对象
     */
    public static FilesetTemplatePo fromFilesetTemplate(FilesetTemplate source) {
        FilesetTemplatePo target = new FilesetTemplatePo();
        BeanUtils.copyProperties(source, target);
        target.setName(source.getName().trim());
        target.setFiles(JSONObject.writeValueAsString(source.getFiles()));
        target.setFilters(JSONObject.writeValueAsString(source.getFilters()));
        return target;
    }
}

