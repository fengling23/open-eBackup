/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 */

package com.huawei.oceanprotect.host.protection.access.provider.template.service.impl;

import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILEPATH_MAX_LENGTH;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_FILTERS;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_PATHS;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_TEMPLATE_ID;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.FILESET_EXT_TEMPLATE_NAME;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.PAGE_SIZE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.SINGLE_USER_TEMPLATE_MAX_SIZE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_QUERY_KEY_NAME;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_QUERY_KEY_OS_TYPE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_SQL_KEY_NAME;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_SQL_KEY_OS_TYPE;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_SQL_KEY_TEMPLATE_ID;
import static com.huawei.oceanprotect.host.protection.access.provider.constant.HostConstant.TEMPLATE_SQL_KEY_USER_ID;
import static com.huawei.oceanprotect.host.protection.access.provider.enums.HostErrorCode.TEMPLATE_BEING_USED;

import com.huawei.oceanprotect.client.resource.manager.constant.CrmConstant;
import com.huawei.oceanprotect.host.protection.access.provider.template.dao.FilesetTemplateDao;
import com.huawei.oceanprotect.host.protection.access.provider.template.dto.FilesetTemplate;
import com.huawei.oceanprotect.host.protection.access.provider.template.dto.FilesetTemplatePo;
import com.huawei.oceanprotect.host.protection.access.provider.template.dto.Filter;
import com.huawei.oceanprotect.host.protection.access.provider.template.service.FilesetTemplateService;
import com.huawei.oceanprotect.host.protection.access.provider.template.service.ParamValidator;
import com.huawei.oceanprotect.system.base.user.common.enums.ResourceSetScopeModuleEnum;
import com.huawei.oceanprotect.system.base.user.entity.ResourceSetResourceBo;
import com.huawei.oceanprotect.system.base.user.service.ResourceSetApi;

import com.alibaba.fastjson.JSON;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.core.metadata.IPage;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;

import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.base.PageListResponse;
import openbackup.data.protection.access.provider.sdk.filetemplate.FileSetTemplateServiceApi;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.common.constants.CommonErrorCode;
import openbackup.system.base.common.constants.ErrorCodeConstant;
import openbackup.system.base.common.constants.TokenBo;
import openbackup.system.base.common.exception.LegoCheckedException;
import openbackup.system.base.common.utils.JSONArray;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.sdk.user.enums.ResourceSetTypeEnum;
import openbackup.system.base.util.DefaultRoleHelper;
import openbackup.system.base.util.IdUtil;

import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.util.CollectionUtils;

import java.sql.Timestamp;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Objects;
import java.util.UUID;
import java.util.stream.Collectors;

/**
 * 文件集模板增删改查实现类
 *
 * @author z30009433
 * @version [OceanProtect X8000 1.2.1]
 * @since 2022-04-12
 */
@Slf4j
@Service
public class FilesetTemplateServiceImpl implements FilesetTemplateService, FileSetTemplateServiceApi {
    /**
     * 不能保护的路径
     */
    private static final List<String> INVALID_FILE_PATH = Arrays.asList("/proc", "/dev", "/run");

    private final FilesetTemplateDao filesetTemplateDao;

    private final ResourceService resourceService;

    private final ResourceSetApi resourceSetApi;

    /**
     * constructor
     *
     * @param filesetTemplateDao filesetTemplateDao
     * @param resourceService resourceService
     * @param resourceSetApi resourceSetApi
     */
    public FilesetTemplateServiceImpl(FilesetTemplateDao filesetTemplateDao, ResourceService resourceService,
        ResourceSetApi resourceSetApi) {
        this.filesetTemplateDao = filesetTemplateDao;
        this.resourceService = resourceService;
        this.resourceSetApi = resourceSetApi;
    }

    @Override
    public String create(FilesetTemplate filesetTemplate) {
        log.info("Start to create fileset template. filesetTemplate:{}", JSONObject.fromObject(filesetTemplate));

        // 校验保护的文件路径是否合法
        checkProtectFilePath(filesetTemplate.getFiles(), filesetTemplate.getOsType());

        // 1. 校验该用户创建的模板数量是否超过阈值
        String userId = TokenBo.get().getUser().getId();
        checkFilesetTempNum(userId);

        // 2. 校验模板参数
        checkTemplateParams(filesetTemplate, true);

        // 3. 入库
        String uuid = saveFileSetTemplate(filesetTemplate, userId);
        log.info("Success to create fileset template. name:{}, templateId:{}", filesetTemplate.getName(), uuid);
        createResourceSetRelation(uuid, userId);
        return uuid;
    }

    /**
     * 创建资源集填充
     *
     * @param uuid 文件集模块id
     * @param userId 用户id
     */
    private void createResourceSetRelation(String uuid, String userId) {
        ResourceSetResourceBo resourceSetResourceBo = new ResourceSetResourceBo();
        resourceSetResourceBo.setResourceObjectId(uuid);
        resourceSetResourceBo.setUserId(userId);
        resourceSetResourceBo.setIsManualAdd(Boolean.TRUE);
        resourceSetResourceBo.setType(ResourceSetTypeEnum.RESOURCE);
        resourceSetResourceBo.setScopeModule(ResourceSetScopeModuleEnum.FILE_SET_TEMPLATE.getType());
        resourceSetApi.addResourceSetRelation(resourceSetResourceBo);
    }

    private void checkProtectFilePath(List<String> files, String ostype) {
        // 检查路径长度
        checkProtectFilePathLength(files);

        // 跨目录校验
        checkProtectFilePathCrossCatalog(files);

        // 判断系统类型 检查路径格式
        checkProtectFilePathFormat(files, ostype);

        // 检查是否含有无效路径
        checkProtectFilePathInvalid(files);
    }

    private void checkProtectFilePathLength(List<String> files) {
        for (String file : files) {
            if (file.length() > FILEPATH_MAX_LENGTH) {
                throw new LegoCheckedException(CommonErrorCode.OPERATION_FAILED,
                        "The file path is too long, please enter the correct path.");
            }
        }
    }

    private void checkProtectFilePathCrossCatalog(List<String> files) {
        for (String file : files) {
            if (file.contains("../") || file.contains("./")) {
                throw new LegoCheckedException(CommonErrorCode.OPERATION_FAILED,
                        "The path does not meet the requirements, please enter the correct path.");
            }
        }
    }

    private void checkProtectFilePathFormat(List<String> files, String ostype) {
        if (StringUtils.lowerCase(ostype).equals(CrmConstant.WINDOWS)) {
            for (String file : files) {
                if (!(ParamValidator.WIN_PATH_PATTERN.matcher(file).find())) {
                    throw new LegoCheckedException(CommonErrorCode.OPERATION_FAILED,
                            "The file path format is mismatch, please enter the correct path.");
                }
                if (file.startsWith("C:\\DataBackup\\") || file.equals("C:\\DataBackup")) {
                    throw new LegoCheckedException(CommonErrorCode.OPERATION_FAILED,
                            "The path does not meet the requirements, please enter the correct path.");
                }
            }
        } else {
            for (String file : files) {
                if (!(ParamValidator.LINUX_PATH_PATTERN.matcher(file).find())) {
                    throw new LegoCheckedException(CommonErrorCode.OPERATION_FAILED,
                            "The file path format is mismatch, please enter the correct path.");
                }
                if (file.startsWith("/opt/DataBackup/") || file.equals("/opt/DataBackup")) {
                    throw new LegoCheckedException(CommonErrorCode.OPERATION_FAILED,
                            "The path does not meet the requirements, please enter the correct path.");
                }
            }
        }
    }

    private void checkProtectFilePathInvalid(List<String> files) {
        for (String invalidFilePath : INVALID_FILE_PATH) {
            for (String file : files) {
                if (file.startsWith(invalidFilePath)) {
                    throw new LegoCheckedException(CommonErrorCode.OPERATION_FAILED,
                            "The path does not meet the requirements, please enter the correct path.");
                }
            }
        }
    }

    @Override
    @Transactional
    public void update(FilesetTemplate updateTemplate) {
        log.info("Start to update fileset template. templateId:{}", updateTemplate.getUuid());

        // 校验保护的文件路径是否合法
        checkProtectFilePath(updateTemplate.getFiles(), updateTemplate.getOsType());

        // 1. 校验是否存在模板
        FilesetTemplatePo templatePo = filesetTemplateDao.selectById(updateTemplate.getUuid());
        if (templatePo == null) {
            throw new LegoCheckedException(CommonErrorCode.OBJ_NOT_EXIST, "The fileset template is not exist.");
        }

        // 2. 校验是否有修改权限
        checkOperationPermissions(templatePo.getUserId());

        // 3. 校验模板参数
        boolean isNeedCheckNameRepeated = !templatePo.getName().equals(updateTemplate.getName());
        log.info("isNeedCheckNameRepeated: {}. name1: {}, name2: {}", isNeedCheckNameRepeated, templatePo.getName(),
            updateTemplate.getName());
        checkTemplateParams(updateTemplate, isNeedCheckNameRepeated);

        // 4. 操作系统类型不能修改
        cannotChangeOsTypeWhenTemplate(updateTemplate.getOsType(), templatePo.getOsType());

        // 5. 更新
        int associatedFilesetsNum = countResourceWithTemplateId(updateTemplate.getUuid());
        updateFilesetTemplate(updateTemplate, associatedFilesetsNum);
        log.info("Success to update fileset template. templateId:{}", updateTemplate.getUuid());
    }

    @Override
    @Transactional
    public void delete(String templateId) {
        log.info("Start to delete fileset template. templateId:{}", templateId);

        // 1. 校验是否存在模板
        FilesetTemplatePo templatePo = filesetTemplateDao.selectById(templateId);
        if (templatePo == null) {
            throw new LegoCheckedException(CommonErrorCode.OBJ_NOT_EXIST, "The fileset template is not exist.");
        }

        // 2. 校验是否有删除权限
        checkOperationPermissions(templatePo.getUserId());

        // 3. 校验模板是否正在被文件集资源使用
        checkTemplateBeUsing(templatePo.getName(), templateId);

        // 4. 删除
        filesetTemplateDao.deleteById(templateId);
        log.info("Success to delete fileset template. templateId:{}", templateId);
        resourceSetApi.deleteResourceSetRelation(templateId, ResourceSetTypeEnum.FILE_SET_TEMPLATE);
    }

    @Override
    public FilesetTemplate queryFilesetTemplateById(String templateId) {
        log.info("Start to query fileset template by templateId:{}", templateId);
        TokenBo.UserBo user = TokenBo.get().getUser();
        return queryFilesetTemplateById(templateId, user);
    }

    @Override
    public FilesetTemplate queryFilesetTemplateById(String templateId, TokenBo.UserBo user) {
        QueryWrapper<FilesetTemplatePo> wrapper = new QueryWrapper<>();
        wrapper.eq(TEMPLATE_SQL_KEY_TEMPLATE_ID, templateId);
        if (user != null && !IdUtil.isUUID(user.getDomainId())) {
            throw new LegoCheckedException(ErrorCodeConstant.ERR_PARAM, "user domain id incorrect");
        }
        if (user != null) {
            wrapper.inSql(TEMPLATE_SQL_KEY_TEMPLATE_ID, "select resource_object_id from t_domain_r_resource_object "
                + "where domain_id = '" + user.getDomainId()
                + "' and type='" + ResourceSetTypeEnum.RESOURCE.getType() + "'");
        }
        FilesetTemplatePo templatePo = filesetTemplateDao.selectOne(wrapper);
        return templatePo == null ? null : FilesetTemplatePo.toFilesetTemplate(templatePo);
    }

    @Override
    public PageListResponse<FilesetTemplate> list(int pageNo, int pageSize, String conditionsStr, String orders) {
        log.info("Start to query fileset template. pageNo:{}, pageSize:{}, conditions:{}, orders:{}", pageNo, pageSize,
            conditionsStr, orders);
        JSONObject conditionsJsonObject = JSONObject.fromObject(conditionsStr);
        Map<String, Object> conditions = JSONObject.toMap(conditionsJsonObject, Object.class);

        // 1. 校验查询参数
        ParamValidator.checkQueryCondition(conditions);

        // 2. 列表查询
        IPage<FilesetTemplatePo> pageDates = queryTemplateByPage(pageNo, pageSize, conditions);

        // 3. 转换文件集对象，并查询模板对应的文件集资源数
        log.info("Convert template list.");
        List<FilesetTemplate> templates = pageDates.getRecords()
            .stream()
            .map(FilesetTemplatePo::toFilesetTemplate)
            .map(this::queryAssociatedFilesetsNum)
            .collect(Collectors.toList());

        // 4. 组装返回体
        PageListResponse<FilesetTemplate> response = new PageListResponse<>();
        response.setRecords(templates);
        response.setTotalCount((int) pageDates.getTotal());
        log.info("Success to query fileset template. totalCount:{}", pageDates.getTotal());
        return response;
    }

    private IPage<FilesetTemplatePo> queryTemplateByPage(int pageNo, int pageSize, Map<String, Object> conditions) {
        String nameParam = conditions.get(TEMPLATE_QUERY_KEY_NAME) instanceof String ? (String) conditions.get(
            TEMPLATE_QUERY_KEY_NAME) : null;
        List<String> osTypeParams = JSONArray.toCollection(
            JSONArray.fromObject(conditions.get(TEMPLATE_QUERY_KEY_OS_TYPE)), String.class);
        log.info("query by name: {}, by osType = {}", nameParam, osTypeParams);
        QueryWrapper<FilesetTemplatePo> wrapper = new QueryWrapper<>();
        // 查询条件中包含模板名称(忽略大小写)
        wrapper.like(StringUtils.isNotBlank(nameParam), "lower(" + TEMPLATE_SQL_KEY_NAME + ")",
            StringUtils.lowerCase(nameParam));
        // 查询条件中包含操作系统类型
        wrapper.in(!CollectionUtils.isEmpty(osTypeParams), TEMPLATE_SQL_KEY_OS_TYPE, osTypeParams);
        TokenBo.UserBo user = TokenBo.get().getUser();
        if (!IdUtil.isUUID(user.getDomainId())) {
            throw new LegoCheckedException(ErrorCodeConstant.ERR_PARAM, "user domain id incorrect");
        }
        wrapper.inSql(TEMPLATE_SQL_KEY_TEMPLATE_ID, "select resource_object_id from t_domain_r_resource_object "
            + "where domain_id = '" + user.getDomainId()
            + "' and type='" + ResourceSetTypeEnum.RESOURCE.getType() + "'");
        if (!VerifyUtil.isEmpty(conditions.get("resourceSetId"))) {
            if (!IdUtil.isUUID(conditions.get("resourceSetId").toString())) {
                throw new LegoCheckedException(ErrorCodeConstant.ERR_PARAM, "resource set id incorrect");
            }
            wrapper.inSql(TEMPLATE_SQL_KEY_TEMPLATE_ID,
                "select resource_object_id from t_resource_set_r_resource_object " + "where resource_set_id = '"
                    + conditions.get("resourceSetId") + "'");
        }
        IPage<FilesetTemplatePo> pageInfo = new Page<>(pageNo, pageSize);
        wrapper = wrapper.orderByDesc("create_time");
        return filesetTemplateDao.selectPage(pageInfo, wrapper);
    }

    private FilesetTemplate queryAssociatedFilesetsNum(FilesetTemplate filesetTemplate) {
        Map<String, Object> tmpConditions = new HashMap<>();
        tmpConditions.put(FILESET_EXT_TEMPLATE_ID, filesetTemplate.getUuid());
        PageListResponse<ProtectedResource> response = resourceService.query(0, 0, tmpConditions);
        filesetTemplate.setAssociatedFilesetsNum(Objects.isNull(response) ? 0 : response.getTotalCount());
        return filesetTemplate;
    }

    private void checkTemplateParams(FilesetTemplate template, boolean isNeedCheckNameRepeated) {
        // 重名校验
        if (isNeedCheckNameRepeated) {
            checkNameRepeated(template.getName());
        }

        // 操作系统类型 校验
        ParamValidator.validateFileSetOsType(template.getOsType());

        // 保护的目录或文件列表 校验 根据操作系统类型
        ParamValidator.validateFileSetPaths(template.getFiles(), template.getOsType());

        // 过滤规则 校验
        ParamValidator.validateFileSetFilters(template.getFilters(), template.getOsType());
    }

    private void checkOperationPermissions(String templateUserId) {
        TokenBo.UserBo user = TokenBo.get().getUser();
        log.debug("templateUserId:{}, operate user id = {}", templateUserId, TokenBo.get().getUser().getId());
        if (DefaultRoleHelper.isAdminOrAudit(user.getId())) {
            // 系统管理员都可以修改
            return;
        }
        if (!user.getId().equals(templateUserId)) {
            // 数据保护管理员只能修改自己的
            throw new LegoCheckedException(CommonErrorCode.ACCESS_DENIED, "Access denied.");
        }
    }

    private String saveFileSetTemplate(FilesetTemplate resource, String userId) {
        FilesetTemplatePo target = FilesetTemplatePo.fromFilesetTemplate(resource);
        String uuid = UUID.randomUUID().toString();
        target.setUuid(uuid);
        target.setUserId(userId);
        target.setCreateTime(new Timestamp(System.currentTimeMillis()));
        filesetTemplateDao.insert(target);
        return uuid;
    }

    private void updateFilesetTemplate(FilesetTemplate template, int associatedFilesetsNum) {
        FilesetTemplatePo target = FilesetTemplatePo.fromFilesetTemplate(template);
        target.setUpdateTime(new Timestamp(System.currentTimeMillis()));
        filesetTemplateDao.updateById(target);

        // 更新所有文件集资源 扩展信息
        if (associatedFilesetsNum != 0) {
            updateAllResourceExtend(template, associatedFilesetsNum);
        }
    }

    private void updateAllResourceExtend(FilesetTemplate template, int associatedFilesetsNum) {
        String templateId = template.getUuid();
        String pathsStr = JSON.toJSONString(FilesetTemplate.convertToTaskResources(template.getFiles()));
        String filtersStr = JSON.toJSONString(Filter.convertToTaskResourceFilters(template.getFilters()));

        int totalPage = associatedFilesetsNum / PAGE_SIZE + (associatedFilesetsNum % PAGE_SIZE == 0 ? 0 : 1);
        int pageNo = 0;
        while (pageNo < totalPage) {
            PageListResponse<ProtectedResource> resources = queryResourceWithTemplateId(templateId, pageNo, PAGE_SIZE);
            List<ProtectedResource> protectedResources = resources.getRecords();
            protectedResources.forEach(protectedResource -> {
                Map<String, String> extendInfo = protectedResource.getExtendInfo();
                extendInfo.put(FILESET_EXT_TEMPLATE_NAME, template.getName());
                extendInfo.put(FILESET_EXT_PATHS, pathsStr);
                extendInfo.put(FILESET_EXT_FILTERS, filtersStr);
                protectedResource.setExtendInfo(extendInfo);
            });
            ProtectedResource[] resourcesArray = protectedResources.toArray(new ProtectedResource[0]);
            log.info("update resource size: {}", protectedResources.size());
            resourceService.update(resourcesArray);
            pageNo++;
        }
    }

    private void checkFilesetTempNum(String userId) {
        QueryWrapper<FilesetTemplatePo> wrapper = new QueryWrapper<>();
        wrapper.eq(TEMPLATE_SQL_KEY_USER_ID, userId);
        int count = filesetTemplateDao.selectCount(wrapper).intValue();
        log.info("The user has created fileset templates, count: {}", count);
        if (count >= SINGLE_USER_TEMPLATE_MAX_SIZE) {
            throw new LegoCheckedException(CommonErrorCode.NUMBER_LIMIT,
                new String[] {String.valueOf(SINGLE_USER_TEMPLATE_MAX_SIZE)},
                "The user has created 128 fileset templates.");
        }
    }

    private void checkNameRepeated(String name) {
        QueryWrapper<FilesetTemplatePo> wrapper = new QueryWrapper<>();
        wrapper.eq(TEMPLATE_SQL_KEY_NAME, name.trim());
        if (filesetTemplateDao.selectCount(wrapper) > 0) {
            throw new LegoCheckedException(CommonErrorCode.DUPLICATE_NAME, "The fileset template name repeated.");
        }
    }

    private void cannotChangeOsTypeWhenTemplate(String newOsType, String oldOsType) {
        if (!oldOsType.toLowerCase(Locale.ENGLISH).equals(newOsType.toLowerCase(Locale.ENGLISH))) {
            throw new LegoCheckedException(CommonErrorCode.ILLEGAL_PARAM,
                "can not change osType when template being used");
        }
    }

    private void checkTemplateBeUsing(String name, String templateId) {
        if (countResourceWithTemplateId(templateId) != 0) {
            throw new LegoCheckedException(TEMPLATE_BEING_USED.getCode(), new String[] {name},
                "The fileset template is using.");
        }
    }

    private int countResourceWithTemplateId(String templateId) {
        PageListResponse<ProtectedResource> resources = queryResourceWithTemplateId(templateId, 0, 1);
        return Objects.isNull(resources) ? 0 : resources.getTotalCount();
    }

    private PageListResponse<ProtectedResource> queryResourceWithTemplateId(String templateId, int pageNo,
        int pageSize) {
        Map<String, Object> filter = new HashMap<>();
        filter.put(FILESET_EXT_TEMPLATE_ID, templateId);
        return resourceService.query(pageNo, pageSize, filter);
    }

    @Override
    public boolean existFileSetTemplate(String fileSetTemplateId) {
        QueryWrapper<FilesetTemplatePo> wrapper = new QueryWrapper<>();
        wrapper.eq(TEMPLATE_SQL_KEY_TEMPLATE_ID, fileSetTemplateId);
        return filesetTemplateDao.exists(wrapper);
    }

    @Override
    public List<String> getFileSetTemplateIdList() {
        return filesetTemplateDao.selectList(new QueryWrapper<>())
            .stream()
            .map(FilesetTemplatePo::getUuid)
            .collect(Collectors.toList());
    }
}
