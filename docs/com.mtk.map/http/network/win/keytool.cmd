@echo off
setlocal
if not defined CC set "CC=tcc"
set "out=%CD%\mix-keytool.exe"
pushd "%~dp0..\..\..\..\..\third_party\lmx_c99_compact\vendor" || exit /b 2
setlocal EnableDelayedExpansion
rem Use relative source names so the command fits cmd's length limit.
set "pkg=../../../lmx-dev/libraries/crypto"
set "src=../../../docs/com.mtk.map/http/network/win"
set "flags=-L%pkg%"
set "files="
for /f "usebackq eol=# tokens=1,* delims==" %%A in ("%pkg%/crypto.defines") do (
    if "%%A"=="win.defines" set "flags=!flags! %%B"
    if "%%A"=="win.libraries" for %%L in (%%B) do set "flags=!flags! -l%%L"
    for %%K in (default.include win.include) do if "%%A"=="%%K" (
        set "inc=%%B"
        if "!inc:~0,2!"=="./" set "inc=%pkg%/!inc:~2!"
        set "flags=!flags! -I!inc!"
    )
)
for /f "usebackq eol=#" %%S in ("%pkg%/crypto.sources") do set "files=!files! %%S"
"%CC%" -municode -std=c99 -Werror -Wimplicit-function-declaration %flags% "%src%/keytool.c" "%src%/pins_advapi32.def" %files% -o "!out!"
set "result=%errorlevel%"
popd
exit /b %result%
