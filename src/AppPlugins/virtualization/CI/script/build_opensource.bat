rem @echo on
setlocal EnableDelayedExpansion
set Drive=%~d0
set CurBatPath=%~dp0
echo CurBatPath is %CurBatPath%
set open_source_obligation_path=%1

call :main
goto :eof

:clean
    rd /s /q  %PluginRootPath%Module
    rd /s /q  %PluginRootPath%framework
goto :eof

:build_plugin
    cd %CurBatPath%..\..\build
    call build.bat %open_source_obligation_path%
goto :eof


:main
    echo "#######################################################################################################"
    echo Start Build VirtualizationPlugin.
    echo "#######################################################################################################"

    call :build_plugin

    echo "#######################################################################################################"
    echo VirtualizationPlugin Build success.
    echo "#######################################################################################################"
goto :eof