/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package openbackup.demo.protection.access.provider.constant;

/**
 * Host模块的通用常量
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-05-12
 */
public class HostConstant {
    /**
     * 文件集模板查询条件key：name
     */
    public static final String TEMPLATE_QUERY_KEY_NAME = "name";

    /**
     * 文件集模板查询条件key：osType
     */
    public static final String TEMPLATE_QUERY_KEY_OS_TYPE = "osType";

    /**
     * 文件集模板查询条件key：resourceSetId
     */
    public static final String TEMPLATE_RESOURCE_SET_ID = "resourceSetId";

    /**
     * 文件集模板数据库查询条件key：name
     */
    public static final String TEMPLATE_SQL_KEY_NAME = "name";

    /**
     * 文件集模板数据库查询条件key：uuid
     */
    public static final String TEMPLATE_SQL_KEY_TEMPLATE_ID = "uuid";

    /**
     * 文件集模板数据库查询条件key：user_id
     */
    public static final String TEMPLATE_SQL_KEY_USER_ID = "user_id";

    /**
     * 文件集模板数据库查询条件key：os_type
     */
    public static final String TEMPLATE_SQL_KEY_OS_TYPE = "os_type";

    /**
     * 默认查询资源分页大小
     */
    public static final int PAGE_SIZE = 100;

    /**
     * 单个用户最多能创建128个的文件集模板
     */
    public static final int SINGLE_USER_TEMPLATE_MAX_SIZE = 128;

    /**
     * 选择路径最大个数
     */
    public static final int FILES_MAX_SIZE = 64;

    /**
     * 过滤条件总条数最大值
     */
    public static final int FILTER_VALUES_MAX_SIZE = 32;

    /**
     * 单个路径最大长度
     */
    public static final int FILEPATH_MAX_LENGTH = 1024;

    /**
     * 文件集资源扩展字段key：关联的文件集模板id
     */
    public static final String FILESET_EXT_TEMPLATE_ID = "templateId";

    /**
     * 文件集资源扩展字段key：关联的文件集模板Name
     */
    public static final String FILESET_EXT_TEMPLATE_NAME = "templateName";

    /**
     * 文件集资源扩展字段key：路径列表
     */
    public static final String FILESET_EXT_PATHS = "paths";

    /**
     * 文件集资源扩展字段key：过滤规则列表
     */
    public static final String FILESET_EXT_FILTERS = "filters";

    /**
     * 文件集插件 扩展字段key：保护sla信息
     */
    public static final String FILESET_PLUGIN_EXT_PROTOCOL = "protocol";

    /**
     * 文件集插件 扩展字段key：fileType:（聚合：aggregate,非聚合native）
     */
    public static final String FILESET_PLUGIN_EXT_FILETYPE = "fileType";

    /**
     * 文件集插件 扩展字段key：directory，待浏览的文件夹路径
     */
    public static final String FILESET_PLUGIN_EXT_DIRECTORY = "directory";

    /**
     * 父资源uuid
     */
    public static final String PARENT_UUID = "parentUuid";

    /**
     * 非聚合native
     */
    public static final String NATIVE = "native";

    /**
     * 卷
     */
    public static final String VOLUME = "volume";

    /**
     * 配置了lan-free
     */
    public static final String IS_ADD_LAN_FREE = "1";

    /**
     * Agent 返回的成功错误码
     */
    public static final String SUCCESS = "0";

    /**
     * root_uuid
     */
    public static final String ROOT_UUID = "rootUuid";

    /**
     * SUB_TYPE
     */
    public static final String SUB_TYPE = "subType";

    /**
     * 备份操作系统
     */
    public static final String OS_BACKUP_SWITCH = "is_OS_backup";

    /**
     * 恢复操作系统
     */
    public static final String OS_RESTORE_SWITCH = "is_OS_restore";

    /**
     *  增量恢复
     */
    public static final String IS_ACCUMULATE = "isAccumulate";

    /**
     * true
     */
    public static final String TRUE_VALUE = "true";

    /**
     * disk
     */
    public static final String DISK = "disk";

    private HostConstant() {
    }
}
