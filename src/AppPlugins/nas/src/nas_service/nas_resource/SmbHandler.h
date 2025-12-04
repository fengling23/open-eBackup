/*
 * Copyright (c) Huawei Technologies Co., Ltd. 2022-2022. All rights reserved.
 * Author: madingding 00615939
 * Create: 2022/06/01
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
