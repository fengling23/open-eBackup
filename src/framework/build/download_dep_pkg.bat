rem @echo off
setlocal EnableDelayedExpansion
set open_source_obligation_path=%1
set CurBatPath=%~dp0
echo CurBatPath is %CurBatPath%
set PluginRootPath=%CurBatPath%..\..
set FrameworkRootPath=%CurBatPath%..
echo PluginRootPath is %PluginRootPath%

if exist %PluginRootPath%\EXT_Pkg  rd /S /Q %PluginRootPath%\EXT_Pkg
if not exist %PluginRootPath%\EXT_Pkg  mkdir %PluginRootPath%\EXT_Pkg

if exist %FrameworkRootPath%\vc_redist  rd /S /Q %FrameworkRootPath%\vc_redist
if not exist %FrameworkRootPath%\vc_redist  mkdir %FrameworkRootPath%\vc_redist

copy /y %open_source_obligation_path%\dependency\Windows\plugin_sdk.zip %PluginRootPath%\EXT_Pkg
copy /y %open_source_obligation_path%\ThirdParty\Windows2012\x64\third_party_groupware\vc_redist %FrameworkRootPath%\vc_redist

7z.exe x -y "%PluginRootPath%\EXT_Pkg\plugin_sdk.zip" -o%PluginRootPath%\EXT_Pkg


set VsprjPath=%PluginRootPath%\Windows_Compile\vsprj
echo VsprjPath is %VsprjPath%

COPY /Y  %PluginRootPath%\EXT_Pkg\lib\agentsdk.lib               %VsprjPath%\bin\bin\

COPY /Y  %PluginRootPath%\EXT_Pkg\lib\agentsdk.dll              %VsprjPath%\bin\bin\

if not exist %PluginRootPath%\framework\dep\agent_sdk  mkdir %PluginRootPath%\framework\dep\agent_sdk
if not exist %PluginRootPath%\framework\dep\agent_sdk\include  mkdir %PluginRootPath%\framework\dep\agent_sdk\include
xcopy /y /e %PluginRootPath%\EXT_Pkg\include   %PluginRootPath%\framework\dep\agent_sdk\include


endlocal

goto :eof
     echo "Finish"
     Exit