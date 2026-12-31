@echo off
c:
if exist c:\lmxsrc\nul goto exists
md c:\lmxsrc
cd \lmxsrc
setlocal
set PATH=E:\MINGW\BIN;%PATH%
set TEMP=C:\lmxsrc
set TMP=C:\lmxsrc
copy E:\nt.c .
copy E:\lmx.lmx .
copy E:\*.h .
gcc --version
gcc -std=c99 -march=i686 -O0 -static-libgcc -include abi.h -include files.h -D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -I. -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 -Wl,--stack,8388608 -s -o lmx.exe nt.c -mconsole 2>build.log
if errorlevel 1 goto err
lmx.exe
goto end
:err
type build.log
:end
endlocal
goto finish
:exists
echo Select a fresh C:\lmxsrc directory first
:finish
