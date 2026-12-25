@echo off
setlocal
pushd "%~dp0" || exit /b 2
ver
for %%T in (files sessions console) do (
    echo [Commander] %%T
    .\test_%%T.exe
    if errorlevel 1 goto failed
)
echo PASS Commander Windows
popd
exit /b 0
:failed
set "result=%errorlevel%"
echo FAIL Commander Windows, code %result%
popd
exit /b %result%
