rem windows开源编包入口

set CURRENTPATH=%~dp0
set AGENT_WORK_SPACE=%CURRENTPATH%..\..\
cd %AGENT_WORK_SPACE%\Agent\build\ms

call agent_prepare.bat "%~1"
if %ERRORLEVEL% NEQ 0 (
    echo "Call agent_make.bat fail."
    exit /b 1
)

call agent_make.bat compile64agent
if %ERRORLEVEL% NEQ 0 (
    echo "Call agent_make.bat fail."
    call %AGENT_WORK_SPACE%build\ms\agent_make.bat Clean64Openssl
    exit /b 1
)

call agent_pack.bat
exit %ERRORLEVEL%