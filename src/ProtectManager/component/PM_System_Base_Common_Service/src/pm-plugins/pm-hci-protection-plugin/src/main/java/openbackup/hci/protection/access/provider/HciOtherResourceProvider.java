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

import lombok.extern.slf4j.Slf4j;
import openbackup.access.framework.resource.provider.DefaultResourceProvider;
import openbackup.data.protection.access.provider.sdk.resource.ProtectedResource;
import openbackup.system.base.sdk.resource.model.ResourceSubTypeEnum;

import org.springframework.stereotype.Component;

import java.util.Objects;

/**
 * Hci环境类ResourceProvider
 *
 */
@Component
@Slf4j
public class HciOtherResourceProvider extends DefaultResourceProvider {
    @Override
    public boolean supplyDependency(ProtectedResource resource) {
        return true;
    }

    @Override
    public boolean applicable(ProtectedResource object) {
        if (Objects.isNull(object)) {
            log.info("HciOtherResourceProvider applicable object is null");
            return false;
        }
        //log.info("HciOtherResourceProvider applicable type:{} ", object.getSubType());
        return ResourceSubTypeEnum.HCI_CLUSTER.equalsSubType(object.getSubType())
                || ResourceSubTypeEnum.HCI_HOST.equalsSubType(object.getSubType())
                || ResourceSubTypeEnum.HCI_HOST_POOL.equalsSubType(object.getSubType())
                || ResourceSubTypeEnum.HCI_DISK.equalsSubType(object.getSubType())
                || ResourceSubTypeEnum.HCI_STORAGE_POOL.equalsSubType(object.getSubType());
    }
}
