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

set CURRENTPATH=%~dp0
set code_path=%CURRENTPATH%..\
set binary_path=%1
set module=%2

if "%binary_path%" == "" (
    set binary_path=%code_path%\..\open-eBackup-bin
)

if "%module%" == "" (
   set module="all"
)

if "%module%" == "agent" (
    call :pack_agent 
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "file" (
    call :pack_file
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "nas" (
    call :pack_nas
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "object" (
    call :pack_object
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "database" (
    call :pack_database
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "virtualization" (
    call :pack_virtualization
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else (
    call :pack_agent
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)	
    call :pack_file
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :pack_nas
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :pack_object
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :pack_database
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :pack_virtualization
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
)

exit /b 0

:pack_agent
    echo "Start to pack agent..."
    call "%code_path%\src\ProtectAgent\component\protectagent\protectagent\Agent\ci\script\windows_pack_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to pack agent." 
        exit /b 1
    )
    echo "Pack Agent successfully." 
goto:eof

:pack_file
    echo "Start to pack file..."
    call "%code_path%\src\AppPlugins\file\CI\script\pack_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to pack file." 
        exit /b 1
    )
    echo "Pack file successfully." 
goto:eof

:pack_nas
    echo "Start to pack nas..."
    call "%code_path%\src\AppPlugins\nas\CI\script\pack_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to pack nas." 
        exit /b 1
    )
    echo "Pack nas successfully." 
goto:eof

:pack_object
    echo "Start to pack object..."
    call "%code_path%\src\AppPlugins\obs\CI\script\pack_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to pack object." 
        exit /b 1
    )
    echo "Pack object successfully." 
goto:eof

:pack_database
    echo "Start to pack database..."
    call "%code_path%\src\AppPlugins\database\CI\script\pack_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to pack database." 
        exit /b 1
    )
    echo "Pack database successfully." 
goto:eof

:pack_virtualization
    echo "Start to pack virtualization..."
    call "%code_path%\src\AppPlugins\virtualization\CI\script\pack_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to pack virtualization." 
        exit /b 1
    )
    echo "Pack virtualization successfully." 
goto:eof

