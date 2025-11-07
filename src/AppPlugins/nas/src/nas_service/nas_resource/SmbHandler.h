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
#ifndef APPPLUGIN_NAS_SMBHANDLER_H
#define APPPLUGIN_NAS_SMBHANDLER_H
#include "ApplicationManager.h"
#include "smb2/smb2.h"
#include "smb2/libsmb2.h"
class SmbHandler : public ApplicationManager {
public:
    SmbHandler() = default;
    virtual ~SmbHandler() noexcept {}
    void ListNativeResource(FileResourceInfo& resourceInfo,
    const ListResourceParam& listResourceParam) override;
    void ListAggregateResource(FileResourceInfo& resourceInfo,
    const ListResourceParam& listResourceParam) override;
private:
    bool ReadCifsResourceDir(FileResourceInfo& resourceInfo, const ListResourceParam& listResourceParam,
    const std::string& version);
    bool InvokeSmbOpenDir(FileResourceInfo& resourceInfo,
    struct smb2_context* smbContext, const ListResourceParam& listResourceParam, struct smb2_url *url);
    int SetKrbEnvironment(const std::string& krb5CcnameFile, const std::string& krb5ConfigFile);
};
#endif // APPPLUGIN_NAS_SMBHANDLER_H
