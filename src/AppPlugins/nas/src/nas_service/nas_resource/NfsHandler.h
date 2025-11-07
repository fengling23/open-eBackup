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
#ifndef APPPLUGIN_NAS_NFSHANDLER_H
#define APPPLUGIN_NAS_NFSHANDLER_H
#include "ApplicationManager.h"
class NfsHandler : public ApplicationManager {
public:
    NfsHandler() = default;
    virtual ~NfsHandler() noexcept {}
    void ListNativeResource(FileResourceInfo& resourceInfo,
    const ListResourceParam& listResourceParam) override;
    void ListAggregateResource(FileResourceInfo& resourceInfo,
    const ListResourceParam& listResourceParam) override;
};


#endif // APPPLUGIN_NAS_NFSHANDLER_H
