#include "secodeFuzz.h"
#include <stdio.h>
#include <iostream>
#include "stub.h"
#include "gtest/gtest.h"
#include "gmock/gmock.h"
#include "gmock/gmock-actions.h"
#include "NasPlugin.h"
TEST(AllowBackupInLocalNodeDtFuzzTEST, checkAllowBackupOK)
{
    DT_FUZZ_START(0, 100000,(char*)"AllowBackupInLocalNodeDtFuzzTEST" ,0)//startcase， endcase， 名称， seed
    {
        ActionResult returnValue;
        AppProtect::BackupJob job;
        char *authkey = DT_SetGetString(&g_Element[0], 13, 10000,(char *)"cifs_ad_user");
        job.protectObject.auth.authkey = authkey;
        job.protectObject.subType = "NasShare";
        AllowBackupInLocalNode(returnValue, job, AppProtect::BackupLimit::type::NO_LIMIT);
       
        EXPECT_EQ(Module::SUCCESS, returnValue.code);
    }
    DT_FUZZ_END()
    return;
}

