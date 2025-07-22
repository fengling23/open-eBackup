rem windows build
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
    set binary_path=%code_path%\..\open-eBackup-bin\
)

if "%module%" == "" (
   set module="all"
)

if "%module%" == "agent" (
    call :build_agent 
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "file" (
    call :build_file
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "nas" (
    call :build_nas
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "object" (
    call :build_object
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "database" (
    call :build_database
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else if "%module%" == "virtualization" (
    call :build_virtualization
    if %ERRORLEVEL% NEQ 0 (exit /b 1)	
) else (
    call :build_agent
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)	
    call :build_file
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :build_nas
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :build_object
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :build_database
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
    call :build_virtualization
    if %ERRORLEVEL% NEQ 0 ( exit /b 1)
)

exit /b 0

:build_agent
    echo "Start to build agent..."
    call "%code_path%\src\ProtectAgent\component\protectagent\protectagent\Agent\ci\script\windows_build_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to build agent." 
        exit /b 1
    )
    echo "Build Agent successfully." 
goto:eof

:build_file
    echo "Start to build file..."
    call "%code_path%\src\AppPlugins\file\CI\script\build_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to build file." 
        exit /b 1
    )
    echo "Build file successfully." 
goto:eof

:build_nas
    echo "Start to build nas..."
    call "%code_path%\src\AppPlugins\nas\CI\script\build_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to build nas." 
        exit /b 1
    )
    echo "Build nas successfully." 
goto:eof

:build_object
    echo "Start to build object..."
    call "%code_path%\src\AppPlugins\obs\CI\script\build_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to build object." 
        exit /b 1
    )
    echo "Build object successfully." 
goto:eof

:build_database
    echo "Start to build database..."
    call "%code_path%\src\AppPlugins\database\CI\script\build_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to build database." 
        exit /b 1
    )
    echo "Build database successfully." 
goto:eof

:build_virtualization
    echo "Start to build virtualization..."
    call "%code_path%\src\AppPlugins\virtualization\CI\script\build_opensource.bat "%binary_path%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Failed to build virtualization." 
        exit /b 1
    )
    echo "Build virtualization successfully." 
goto:eof

