/*
* This file is a part of the open-eBackup project.
* This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
* If a copy of the MPL was not distributed with this file, You can obtain one at
* http://mozilla.org/MPL/2.0/.
*
* Copyright (c) [2024] Huawei Technologies Co.,Ltd.
*
* THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
* EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
* MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
*/
package openbackup.hci.protection.access.provider;

import com.alibaba.fastjson.JSON;
import lombok.extern.slf4j.Slf4j;
import openbackup.data.protection.access.provider.sdk.copy.CopyCommonInterceptor;
import openbackup.hci.protection.access.dto.HciVolInfo;
import openbackup.system.base.common.utils.JSONObject;
import openbackup.system.base.sdk.copy.model.Copy;
import openbackup.system.base.sdk.dee.model.CopyCatalogsRequest;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.springframework.stereotype.Component;

import java.util.Objects;

/**
 * HciCopyCommonInterceptor
 *
 */
@Slf4j
@Component
public class HciCopyCommonInterceptor implements CopyCommonInterceptor {
    @Override
    public boolean applicable(String resourceSubType) {
        //log.info("HciCopyCommonInterceptor try to applicable, resourceSubType: {}", resourceSubType);
        return ResourceSubTypeEnum.HCI_VM.equalsSubType(resourceSubType);
    }

    @Override
    public void buildCatalogsRequest(Copy copy, CopyCatalogsRequest catalogsRequest) {
        log.info("HciCopyCommonInterceptor try to buildCatalogsRequest, copy is null ?: {}",Objects.isNull(copy) ? "copy null" : "not null");
        log.info("catalogsRequest:{}", Objects.isNull(catalogsRequest) ? "catalogsRequest null" : JSON.toJSONString(catalogsRequest));
        String copyMetaData = HciVolInfo.convert2IndexDiskInfos(JSONObject.fromObject(copy.getProperties()));
        log.info("copyMetaData:{}",copyMetaData.toString());
        catalogsRequest.getCopyInfo().setCopyMetaData(copyMetaData);
    }
}
