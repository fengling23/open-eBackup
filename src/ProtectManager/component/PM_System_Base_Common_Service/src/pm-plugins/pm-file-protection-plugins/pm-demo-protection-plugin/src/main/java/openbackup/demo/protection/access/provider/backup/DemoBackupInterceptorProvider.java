/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package openbackup.demo.protection.access.provider.backup;

import openbackup.demo.protection.access.provider.constant.HostConstant;


import com.baomidou.mybatisplus.core.toolkit.StringUtils;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.backup.v2.BackupInterceptorProvider;
import openbackup.data.protection.access.provider.sdk.backup.v2.BackupTask;
import openbackup.data.protection.access.provider.sdk.base.v2.StorageRepository;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResource;
import openbackup.data.protection.access.provider.sdk.base.v2.TaskResourceFilter;
import openbackup.data.protection.access.provider.sdk.enums.CopyFormatEnum;
import openbackup.data.protection.access.provider.sdk.enums.RepositoryProtocolEnum;
import openbackup.data.protection.access.provider.sdk.enums.RepositoryTypeEnum;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedEnvironment;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.constants.IsmNumberConstant;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;
import openbackup.system.base.util.BeanTools;

import org.springframework.stereotype.Component;

import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;

/**
 * Fileset 备份任务拦截器
 *
 * @author g50023379
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-06-10
 */
@Slf4j
@Component
public class DemoBackupInterceptorProvider implements DemoBackupInterceptorProvider {
    private static final String KEY_DEDUPTION = "deduption";

    private static final String KEY_SMALL_FILE_AGGREGATION = "small_file_aggregation";

    private static final String PERMANENT_INCREMENT = "foreverIncrementBackup";

    private final ResourceService resourceService;

    /**
     * 构造方法
     *
     * @param resourceService 资源服务
     */
    public DemoBackupInterceptorProvider(ResourceService resourceService) {
        this.resourceService = resourceService;
    }

    @Override
    public BackupTask initialize(BackupTask backupTask) {
        log.info("BackupTask start,backupTask jobId is {}", backupTask.getTaskId());

//        // DataLayout 填充
//        Map<String, String> advanceParams = backupTask.getAdvanceParams();
//        String deduption = advanceParams.get(KEY_DEDUPTION);
//        if (!VerifyUtil.isEmpty(deduption)) {
//            backupTask.getDataLayout().setDstDeduption(Boolean.parseBoolean(deduption));
//        }
//        if (StringUtils.equals(backupTask.getAgents().get(0).getAgentOS(), "windows")) {
//            backupTask.getDataLayout().setCharacterSet(1);
//        }
//
//        // 不开启永久增量备份且开启小文件聚合，副本格式设置为目录格式
//        boolean isSmallFileAggregation = Boolean.parseBoolean(advanceParams.get(KEY_SMALL_FILE_AGGREGATION));
//        if (!StringUtils.equals(backupTask.getBackupType(), PERMANENT_INCREMENT) && isSmallFileAggregation) {
//            backupTask.setCopyFormat(CopyFormatEnum.INNER_DIRECTORY.getCopyFormat());
//        }
//
//        // 备份子对象 填充
//        Map<String, String> extendInfo = backupTask.getProtectObject().getExtendInfo();
//        if (StringUtils.isNotEmpty(extendInfo.get(HostConstant.FILESET_EXT_PATHS))) {
//            List<TaskResource> paths = getListFromBackupTask(extendInfo, HostConstant.FILESET_EXT_PATHS,
//                TaskResource.class);
//            backupTask.setProtectSubObjects(paths);
//        }
//
//        // 资源过滤条件 填充
//        List<TaskResourceFilter> filters = getListFromBackupTask(extendInfo, HostConstant.FILESET_EXT_FILTERS,
//            TaskResourceFilter.class);
//        backupTask.setFilters(filters);
//
//        // 更新存储仓
//        updateRepositories(backupTask);

        log.info("Parameters insert success");
        return backupTask;
    }


    /**
     * 从扩展字段中获取任务信息
     *
     * @param extendInfo extendInfo
     * @param advanceParamKey advanceParamKey
     * @param beanClass beanClass
     * @param <T> T
     * @return 任务信息
     */
    protected <T> List<T> getListFromBackupTask(Map<String, String> extendInfo, String advanceParamKey,
        Class<T> beanClass) {
        if (extendInfo == null || !extendInfo.containsKey(advanceParamKey)) {
            log.error("Filesets ExtendInfo is null or there is no {}", advanceParamKey);
            throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM,
                "Filesets ExtendInfo is null or there is no " + advanceParamKey);
        }
        return JSONArray.toCollection(JSONArray.fromObject(extendInfo.get(advanceParamKey)), beanClass);
    }

    @Override
    public boolean applicable(String subType) {
        return Objects.nonNull(subType) && Objects.equals(subType, ResourceSubTypeEnum.FILESET.getType());
    }
}
