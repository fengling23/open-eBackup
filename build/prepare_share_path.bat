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
