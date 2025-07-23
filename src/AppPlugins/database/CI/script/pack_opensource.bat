rem
rem This file is a part of the open-eBackup project.
rem This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
rem If a copy of the MPL was not distributed with this file, You can obtain one at
rem http://mozilla.org/MPL/2.0/.
rem
rem Copyright (c) [2024] Huawei Technologies Co.,Ltd.
rem
rem THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
rem EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
rem MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.
rem
@echo off
setlocal enableextensions

set Drive=%~d0
set CurBatPath=%~dp0
set PACK_LOG="%CurBatPath%CI_PACK.log"
set BASE_PATH=%CurBatPath%..\..\
echo BASE_PATH is %BASE_PATH% >> %PACK_LOG%
set APPLICATIONS_BUILD_PATH=%BASE_PATH%applications\build
set FRAMEWORK_PATH=%BASE_PATH%\framework
set OUTPUT_PKG_PATH=%BASE_PATH%\framework\output_pkg

set PLUGINS_ROOT_PATH=%CurBatPath%..\..\..\

rem open-source-obligation
set open_source_obligation_path=%1
set OPEN_OBLIGATION_TRDPARTY_PATH=%open_source_obligation_path%\ThirdParty
set OPEN_OBLIGATION_PLUGIN_PATH=%open_source_obligation_path%\Plugin

set PYTHON_PLG_PKG_PATH=%open_source_obligation_path%\Plugins\python3_pluginFrame
set MODULE_PKG_PATH=%OPEN_OBLIGATION_PLUGIN_PATH%\Module
set FS_SCANNER_PKG_PATH=%open_source_obligation_path%\FS_SCANNER
set FS_BACKUP_PKG_PATH=%open_source_obligation_path%\FS_BACKUP

set APP_GENERALDB_PKG_PATH=%OPEN_OBLIGATION_PLUGIN_PATH%\AppPlugins_GeneralDB\Windows

call :main
endlocal
goto :eof

:execute_build_script
    call %CurBatPath%\build_opensource.bat %open_source_obligation_path%
    if %errorlevel% NEQ 0 (
        echo Failed to execute the build script! >> %PACK_LOG%
        exit 1
    )
goto :eof

:create_dir
    ::create bin/applications path
    if not exist %OUTPUT_PKG_PATH%\bin\applications mkdir %OUTPUT_PKG_PATH%\bin\applications

    ::create conf path
    if not exist %OUTPUT_PKG_PATH%\conf mkdir %OUTPUT_PKG_PATH%\conf

    ::create service path
    if not exist %OUTPUT_PKG_PATH%\install mkdir %OUTPUT_PKG_PATH%\install
goto :eof

:download_python3_pluginFrame
    set python3_file=python3.pluginFrame.win32.zip
	echo %OUTPUT_PKG_PATH%\install\%python3_file%
    if exist %OUTPUT_PKG_PATH%\install\%python3_file% (
	    %OUTPUT_PKG_PATH%\install\%python3_file%
        del %OUTPUT_PKG_PATH%\install\%python3_file%
    )
    xcopy /e/y %PYTHON_PLG_PKG_PATH%\%python3_file% %OUTPUT_PKG_PATH%\install
    if %errorlevel% NEQ 0 (
        echo Copy %python3_file% plugin error! >> %PACK_LOG%
        exit 1
    )
    echo "======================Copy python3 plugin package successfully=========================" >> %PACK_LOG%
goto :eof

:copy_file
    ::copy plugin_attribute json file
    if not exist %BASE_PATH%\conf\plugin_attribute_*.json (
        echo The plugin attribute json file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\conf\plugin_attribute_*.json %OUTPUT_PKG_PATH%\conf /e/y

    ::copy dll file
    if not exist %BASE_PATH%\lib\*.dll (
        echo The sqlserverPlugin exe file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\framework\*.dll %OUTPUT_PKG_PATH%\bin /e/y

    ::copy sqlserver API file
    if not exist %BASE_PATH%\src\applications\sqlserver\backupAPI\x64\Release\*.exe (
        echo The generaldb plugin dll file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\src\applications\sqlserver\backupAPI\x64\Release\*.exe %OUTPUT_PKG_PATH%\bin /e/y

    ::copy vssTool file
    if not exist %FRAMEWORK_PATH%\lib\VssTool.exe (

        echo VssTool file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %FRAMEWORK_PATH%\lib\VssTool.exe %OUTPUT_PKG_PATH%\bin /e/y

    ::copy other conf file
    xcopy %BASE_PATH%\conf\*.conf %OUTPUT_PKG_PATH%\conf /e/y

    ::copy hcpconf.ini
    if not exist %BASE_PATH%\conf\hcpconf.ini (
        echo The hcpconf.ini file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\conf\hcpconf.ini %OUTPUT_PKG_PATH%\conf /e/y

    ::copy install.bat
    if not exist %BASE_PATH%\install\install.bat (
        echo The install file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\install\install.bat %OUTPUT_PKG_PATH%\install /e/y

    ::copy start.bat
    if not exist %BASE_PATH%\install\start.bat (
        echo The start file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\install\start.bat %OUTPUT_PKG_PATH%\install /e/y

    ::copy python_env.bat
    if not exist %BASE_PATH%\build\python\python_env.bat (
        echo The python_env file cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\build\python\python_env.bat %OUTPUT_PKG_PATH%\install /e/y

    ::copy rpctool
    if not exist %BASE_PATH%\bin\rpctool.exe (
        echo The rpctool.exe cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\bin\rpctool.exe %OUTPUT_PKG_PATH%\bin /e/y
    if not exist %BASE_PATH%\src\tools\script\rpctool.bat (
        echo The rpctool.bat cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\src\tools\script\rpctool.bat %OUTPUT_PKG_PATH%\bin /e/y

    ::copy scan_repo
    if not exist %BASE_PATH%\src\tools\script\scan_repos.py (
        echo The scan_repos.py cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\src\tools\script\scan_repos.py %OUTPUT_PKG_PATH%\bin /e/y

    ::copy applications
    if not exist %BASE_PATH%\applications (
        echo applications cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\applications\. %OUTPUT_PKG_PATH%\bin\applications /e/y

    ::copy confs
    if not exist %BASE_PATH%\applications\conf\. (
        echo conf cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\applications\conf\. %OUTPUT_PKG_PATH%\bin\conf /e/y
goto :eof

:copy_backint
    mkdir %OUTPUT_PKG_PATH%\bin\backint
    if not exist %BASE_PATH%\bin\backint.exe (
        echo The backint.exe cannot be found! >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\bin\backint.exe %OUTPUT_PKG_PATH%\bin\backint /e/y
    xcopy %FRAMEWORK_PATH%\lib\common_util.dll %OUTPUT_PKG_PATH%\bin\backint /e/y
    xcopy %FRAMEWORK_PATH%\lib\log_util.dll %OUTPUT_PKG_PATH%\bin\backint /e/y
    xcopy %FRAMEWORK_PATH%\lib\threadpool.dll %OUTPUT_PKG_PATH%\bin\backint /e/y
    xcopy %FRAMEWORK_PATH%\vc_redist\*.dll   %OUTPUT_PKG_PATH%\bin\backint /e/y
goto :eof
goto :eof

:download_and_pack_scanner
    ::create lib path
    if not exist %BASE_PATH%\lib mkdir %BASE_PATH%\lib
    set scanner_file=Scanner.zip
    if exist %BASE_PATH%\lib\%scanner_file% (
        del %BASE_PATH%\lib\%scanner_file%
    )
    xcopy /e/y %FS_SCANNER_PKG_PATH%\Windows\%scanner_file% %BASE_PATH%\lib
    if %errorlevel% NEQ 0 (
        exit 1
    )
    echo "======================Copy scanner package successfully=========================" >> %PACK_LOG%
    7z.exe x %BASE_PATH%\lib\%scanner_file% -o%BASE_PATH%\lib
    if %errorlevel% NEQ 0 (
        echo "unzip scanner fail!" >> %PACK_LOG%
        exit 1
    )
    echo %BASE_PATH%\lib\
    if not exist %BASE_PATH%\lib\Scanner\*.dll (	
        echo "The Scanner dll file cannot be found!" >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\lib\Scanner\FS_Scanner.dll %OUTPUT_PKG_PATH%\bin /e/y
goto :eof

:download_and_pack_backup
    ::create lib path
    if not exist %BASE_PATH%\lib mkdir %BASE_PATH%\lib
    set fs_backup_file=FS_BACKUP.zip
    if exist %BASE_PATH%\lib\%fs_backup_file% (
        del %BASE_PATH%\lib\%fs_backup_file%
    )

    xcopy /e/y %FS_BACKUP_PKG_PATH%\Windows\%fs_backup_file% %BASE_PATH%\lib
    if %errorlevel% NEQ 0 (
        echo Copy fs backup from cmc error! >> %PACK_LOG%
        exit 1
    )
    echo "======================Copy fs backup package successfully=========================" >> %PACK_LOG%
    7z.exe x %BASE_PATH%\lib\%fs_backup_file% -o%BASE_PATH%\lib\FS_Backup\
    if %errorlevel% NEQ 0 (
        echo "unzip fs backup fail!" >> %PACK_LOG%
        exit 1
    )
    if not exist %BASE_PATH%\lib\FS_Backup\FS_Backup.dll (
        echo "The fs backup dll file cannot be found!" >> %PACK_LOG%
        exit 1
    )
    xcopy %BASE_PATH%\lib\FS_Backup\FS_Backup.dll %OUTPUT_PKG_PATH%\bin /e/y
goto :eof

:execute_app_build
    call %APPLICATIONS_BUILD_PATH%\build.bat %OUTPUT_PKG_PATH%\bin\applications %OUTPUT_PKG_PATH%\conf
    if %errorlevel% NEQ 0 (
        echo Failed to execute the application build script! >> %PACK_LOG%
        exit 1
    )
goto :eof

:copy_app_binary
    set script_dest_path=%OUTPUT_PKG_PATH%\bin\applications
    xcopy /e/y %APP_GENERALDB_PKG_PATH%\plugins\database\applications\. %script_dest_path%
    if %errorlevel% NEQ 0 (
        echo xcopy apps Failed  >> %BUILD_LOG%
        exit 1
    )
goto :eof

:execute_pack_script
    call %FRAMEWORK_PATH%\build\pack.bat
    if %errorlevel% NEQ 0 (
        echo Failed to execute framework pack script! >> %PACK_LOG%
        exit 1
    )
goto :eof

:upload_pack
    xcopy "%FRAMEWORK_PATH%\output_pkg\GeneralDBPlugin.zip" "%open_source_obligation_path%\Plugins\Windows\" /y
goto :eof

:main
    echo "#######################################################################################################"
    echo Start pack GeneralDbPlugin.
    echo Start pack GeneralDbPlugin. >> %PACK_LOG%
    echo "#######################################################################################################"

    call :execute_build_script

    call :create_dir

    call :download_python3_pluginFrame
	
    call :copy_file

    call :copy_backint

    call :download_and_pack_scanner

    @REM call :download_and_pack_backup

    @REM call :execute_app_build

    @REM call :copy_app_binary

    call :execute_pack_script


    call :upload_pack

    echo "#######################################################################################################"
    echo GeneralDbPlugin pack success.
    echo GeneralDbPlugin pack success. >> %PACK_LOG%
    echo "#######################################################################################################"
goto :eof