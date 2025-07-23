rem windows pack
rem ########################################
rem #  This file is part of the open-eBackup project.
rem # Copyright (c) 2024 Huawei Technologies Co.,Ltd.
rem #
rem # open-eBackup is licensed under MPL v2.
rem # You can use this software according to the terms and conditions of the MPL v2.
rem # You may obtain a copy of MPL v2 at:
rem #
rem #          https://www.mozilla.org/en-US/MPL/2.0
rem #
rem # THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
rem # EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
rem # MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
rem # See the MPL v2 for more details.
rem ########################################


@echo off

set share_path=%1
set drive=z:
if exist "%drive%\" (
    echo "%drive% is already exist."
    net user %drive% /delete
)

net use %drive% %share_path%
if %errorlevel% equ 0 (
    echo "Mount %share_path% to %drive% successfully."
) else (

    echo "Mount %share_path% to %drive% failed."
    exit /b 1
)
