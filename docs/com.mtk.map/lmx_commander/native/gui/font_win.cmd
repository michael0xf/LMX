@echo off
setlocal
if "%~1"=="--no-audio" shift /1
if "%~1"=="noaudio" shift /1
if "%~1"=="nographics" set "LMX_NO_GRAPHICS=1"
if "%~1"=="--no-graphics" set "LMX_NO_GRAPHICS=1"
if "%LMX_NO_GRAPHICS%"=="1" (
    echo Building ncfont requires graphics. Remove --no-graphics or unset LMX_NO_GRAPHICS. 1>&2
    exit /b 2
)
if "%~1"=="--" shift /1
if "%~1"=="" (
    echo usage: font_win.cmd OUTPUT_DIRECTORY 1>&2
    exit /b 2
)
set "source=%~dp0font_win.cpp"
if not exist "%~1" (
    mkdir "%~1" || exit /b 1
)
pushd "%~1" || exit /b 1
cl /nologo /std:c++14 /EHsc /O2 /W4 /MT /LD "%source%" /link /OUT:ncfont.dll dwrite.lib
set rc=%errorlevel%
popd
exit /b %rc%
