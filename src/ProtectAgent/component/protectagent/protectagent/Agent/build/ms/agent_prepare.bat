::  This file is a part of the open-eBackup project.
::  This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
::  If a copy of the MPL was not distributed with this file, You can obtain one at
::  http://mozilla.org/MPL/2.0/.
:: 
::  Copyright (c) [2024] Huawei Technologies Co.,Ltd.
:: 
::  THIS SOFTWARE IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTIES OF ANY KIND,
::  EITHER EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO NON-INFRINGEMENT,
::  MERCHANTABILITY OR FIT FOR A PARTICULAR PURPOSE.

@echo on
setlocal DisableDelayedExpansion

rem 使用7z解压时，现将*gz格式解压为*tar格式，然后再次解压，jsoncpp是解压至\dist目录下
set Drive=%~d0
set CURBAT_PATH=%~dp0

set AGENT_ROOT_PATH=%CURBAT_PATH%..\..
set AGENT_OPEN_SRC_PATH=%AGENT_ROOT_PATH%\open_src
set AGENT_OPEN_PLATFORM_PATH=%AGENT_ROOT_PATH%\platform

set OPEN_SRC_FCGI_DIR=fcgi
set OPEN_SRC_JSONCPP_DIR=jsoncpp
set OPEN_SRC_NGINX_DIR=nginx_tmp
set OPEN_SRC_OPENSSL_DIR=openssl
set OPEN_SRC_SQLITE_DIR=sqlite
set OPEN_SRC_SNMP_DIR=snmp++
set OPEN_SRC_TINYXML_DIR=tinyxml
set OPEN_SRC_CURL_DIR=curl
set OPEN_SRC_BOOST_DIR=boost
set OPEN_SRC_THRIFT_DIR=thrift
set OPEN_SRC_LIBEVENT_DIR=libevent
set OPEN_SRC_ZLIB_DIR=zlib

set VERSION_3RD=1.2.1RC1
set SYS_NAME_3RD=Windows2012
set SYS_ARCH_3RD=x64

call :GetKmcConf "%~1"
if %ERRORLEVEL% NEQ 0 (
    echo "Get kmc conf fail."
    exit /b 1
)
echo "Get kmc conf success."

call :GetThridParty "%~1"
if %ERRORLEVEL% NEQ 0 (
    echo "Get third party fail."
    exit /b 1
)
echo "Get third party success."

call :GetVcRedist "%~1"
if %ERRORLEVEL% NEQ 0 (
    echo "Get vc_redist fail."
    exit /b 1
)
echo "Get vc_redist success."

endlocal
goto :EOF

:GetThridParty
    set binary_path=%~1
    set win_third_path=%binary_path%\ThirdParty\%SYS_NAME_3RD%\%SYS_ARCH_3RD%\third_party_groupware
    if not exist "%win_third_path%" (
        echo "No found open 3rd."
        exit /b 1
    )
    set open_3rd_pkg_name=OceanProtect_X8000_%VERSION_3RD%_Opensrc_3rd_SDK_%SYS_NAME_3RD%_%SYS_ARCH_3RD%.zip
    set platform_pkg_name=OceanProtect_X8000_%VERSION_3RD%_Platform_SDK_%SYS_NAME_3RD%_%SYS_ARCH_3RD%.zip
    set platform_pkg_name=platform_agent_windows.zip
    xcopy /y /e "%win_third_path%\%open_3rd_pkg_name%" "%AGENT_OPEN_SRC_PATH%"
    if not exist "%AGENT_OPEN_SRC_PATH%\%open_3rd_pkg_name%" (
        echo "No found open 3rd."
        exit /b 1
    )
    xcopy /y /e "%win_third_path%\%platform_pkg_name%" "%AGENT_OPEN_PLATFORM_PATH%"
    if not exist "%AGENT_OPEN_PLATFORM_PATH%\%platform_pkg_name%" (
        echo "No found platform."
        exit /b 1
    )

    cd "%AGENT_OPEN_SRC_PATH%"
    7z.exe x -y "%open_3rd_pkg_name%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Extract open 3rd fail."
        exit /b 1
    )
	echo "Extract open 3rd success."

    cd "%AGENT_OPEN_PLATFORM_PATH%"
    7z.exe x -y "%platform_pkg_name%"
    if %ERRORLEVEL% NEQ 0 (
        echo "Extract platform fail."
        exit /b 1
    )
	echo "Extract open 3rd success."

    if not exist %AGENT_OPEN_PLATFORM_PATH%\kmc\lib\libsdp.lib (
        echo "Not exist kmc lib %AGENT_OPEN_PLATFORM_PATH%\kmc\lib\libsdp.lib."
        exit /b 1
    )
    xcopy /y /e  %AGENT_OPEN_PLATFORM_PATH%\kmc\lib\libsdp.lib %AGENT_ROOT_PATH%\bin\

    if not exist %AGENT_OPEN_PLATFORM_PATH%\securec\lib\securec.lib (
        echo "Not exist securec lib %AGENT_OPEN_PLATFORM_PATH%\securec\lib\securec.lib."
        exit /b 1
    )
    xcopy /y /e  %AGENT_OPEN_PLATFORM_PATH%\securec\lib\securec.lib %AGENT_ROOT_PATH%\bin\
	exit /b 0

:GetVcRedist
    set binary_path=%~1
    set win_third_path=%binary_path%\ThirdParty\%SYS_NAME_3RD%\%SYS_ARCH_3RD%\third_party_groupware
    if not exist %AGENT_OPEN_SRC_PATH%\vc_redist (
        md %AGENT_OPEN_SRC_PATH%\vc_redist
    )
    xcopy /y /e %win_third_path%\vc_redist\* %AGENT_OPEN_SRC_PATH%\vc_redist
    exit /b 0

:GetKmcConf
    set binary_path=%~1
    if not exist %binary_path%\ThirdParty\common\kmc_conf_agent.zip (
        echo "No kmc conf file %binary_path%\ThirdParty\common\kmc_conf_agent.zip exist."
        exit /b 1
    )
    xcopy /y /e %binary_path%\ThirdParty\common\kmc_conf_agent.zip %AGENT_ROOT_PATH%\conf\
    cd "%AGENT_ROOT_PATH%\conf\"
    7z.exe x -y kmc_conf_agent.zip
    if %ERRORLEVEL% NEQ 0 (
        echo "Extract kmc conf fail."
        exit /b 1
    )
    exit /b 0


:Check_open_src_packages
    echo "Checking the open source package. Please wait..."
    setlocal EnableDelayedExpansion
    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_JSONCPP_DIR% (
        if not exist %AGENT_OPEN_SRC_PATH%\jsoncpp_00.11.0 (
            echo "OpenSrc package[jsoncpp_00.11.0] is not exist."
            exit 1
        )
        xcopy /y /e %AGENT_OPEN_SRC_PATH%\jsoncpp_00.11.0 %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_JSONCPP_DIR%\
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_FCGI_DIR% (
        if not exist %AGENT_OPEN_SRC_PATH%\fcgi2 (
            echo "OpenSrc package[%AGENT_OPEN_SRC_PATH%\fcgi2] is not exist."
            exit 1
        )
        xcopy /y /e %AGENT_OPEN_SRC_PATH%\fcgi2 %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_FCGI_DIR%\
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_NGINX_DIR% (
        if not exist %AGENT_OPEN_SRC_PATH%\nginx (
            echo "OpenSrc package[nginx] is not exist."
            exit 1
        )
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_SQLITE_DIR% (
        echo "OpenSrc package[%OPEN_SRC_SQLITE_DIR%] is not exist."
        exit 1
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_SNMP_DIR% (
        if not exist %AGENT_OPEN_SRC_PATH%\SNMP (
            echo "OpenSrc package[SNMP] is not exist."
            exit 1
        )
        xcopy /y /e %AGENT_OPEN_SRC_PATH%\SNMP %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_SNMP_DIR%\
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_TINYXML_DIR% (
        if not exist %AGENT_OPEN_SRC_PATH%\tinyxml2 (
            echo "OpenSrc package[tinyxml2] is not exist."
            exit 1
        )
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_BOOST_DIR% (
        echo "OpenSrc package[%OPEN_SRC_BOOST_DIR%] is not exist."
        exit 1
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_THRIFT_DIR% (
        echo "OpenSrc package[%OPEN_SRC_THRIFT_DIR%] is not exist."
        exit 1
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_LIBEVENT_DIR% (
        echo "OpenSrc package[%OPEN_SRC_LIBEVENT_DIR%] is not exist."
        exit 1
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_ZLIB_DIR% (
        echo "OpenSrc package[%OPEN_SRC_ZLIB_DIR%] is not exist."
        exit 1
    )

    if not exist %AGENT_OPEN_SRC_PATH%\%OPEN_SRC_OPENSSL_DIR% (
        echo "OpenSrc package[%OPEN_SRC_OPENSSL_DIR%] is not exist."
        exit 1
    )

    endlocal
goto :EOF
