/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2024-2024. All rights reserved.
 */

package openbackup.demo.protection.access.provider;

import com.huawei.oceanprotect.job.constants.JobExtendInfoKeys;
import com.huawei.oceanprotect.job.sdk.JobCommonProvider;

import com.fasterxml.jackson.databind.JsonNode;

import lombok.RequiredArgsConstructor;
import openbackup.data.access.framework.protection.common.util.JobExtendInfoUtil;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.data.protection.access.provider.sdk.resource.ResourceService;
import openbackup.system.base.common.model.job.Job;
import openbackup.system.base.common.utils.VerifyUtil;
import openbackup.system.base.common.utils.json.JsonUtil;
import openbackup.system.base.sdk.copy.CopyRestApi;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.job.model.JobTypeEnum;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.springframework.stereotype.Component;

import java.util.Arrays;
import java.util.Optional;

/**
 * CommonShareCommonJobProvider
 *
 * @author y30044273
 * @version [OceanProtect DataBackup 1.6.0]
 * @since 2024-03-13
 */
@Component
@RequiredArgsConstructor
public class DemoCommonJobProvider implements JobCommonProvider {
    private static final String OS_TYPE = "osType";

    private static final String RES_ENV_OS_NAME_KEY = "environment_os_name";

    private final ResourceService resourceService;

    private final CopyRestApi copyRestApi;

    @Override
    public boolean applicable(String subtype) {
        return ResourceSubTypeEnum.FILESET_DEMO.equalsSubType(subtype);
    }

    @Override
    public void intercept(Job insertJob) {
        if (JobTypeEnum.BACKUP.getValue().equals(insertJob.getType())) {
            Optional<ProtectedResource> resource = resourceService.getBasicResourceById(false, true,
                insertJob.getSourceId());
            resource.ifPresent(res -> JobExtendInfoUtil.insertValueToExtStr(insertJob,
                Arrays.asList(JobExtendInfoKeys.JOB_CONFIG, OS_TYPE), res.getEnvironment().getOsType()));
        }

        if (JobTypeEnum.LIVE_MOUNT.getValue().equals(insertJob.getType())) {
            Copy copy = copyRestApi.queryCopyByID(insertJob.getCopyId());
            JsonNode resourceObj = JsonUtil.read(copy.getResourceProperties(), JsonNode.class);
            String osName = resourceObj.findValue(RES_ENV_OS_NAME_KEY).textValue();
            if (!VerifyUtil.isEmpty(osName)) {
                JobExtendInfoUtil.insertValueToExtStr(insertJob, Arrays.asList(JobExtendInfoKeys.JOB_CONFIG, OS_TYPE),
                    osName);
            }
        }
    }
}
