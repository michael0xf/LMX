@echo off
rem Run from the folder containing probe.c on a clean, disconnected NT4 SP6a guest.
rem Transfer this script with CRLF and probe.c to the same folder.
rem Disable the VM network adapter before booting (QEMU -nic none).
rem Pass absolute local drive paths without spaces. WORK must not already exist.
rem COMPACT is the unpacked Terminal Compact LMX folder. FULLDIR is its
rem matching Full kit's abi\full. MIRROR holds signed modules.lmx and tools\.
rem Example: run.cmd E:\compact\LMX E:\full\LMX\abi\full E:\mirror D:\test 4.7.2-2
rem Keep both sites and logs. Only WORK\passed.txt confirms both runs.
setlocal
if "%4"=="" goto usage
if not "%6"=="" goto usage
set COMPACT=%1
set FULLDIR=%2
set MIRROR=%3
set WORK=%4
set VERSION=%5
if "%5"=="" set VERSION=4.7.2-2
set SYSPATH=%SystemRoot%\system32;%SystemRoot%
set COMSPEC=%SystemRoot%\system32\cmd.exe
set PATH=%SYSPATH%
set PATHEXT=.COM;.EXE;.BAT;.CMD
set LANG=C
set LC_ALL=C
set LMX_APP_DIR=
set COMPILER_PATH=
set GCC_EXEC_PREFIX=
set LIBRARY_PATH=
set CPATH=
set C_INCLUDE_PATH=
set CPLUS_INCLUDE_PATH=
set OBJC_INCLUDE_PATH=
set INCLUDE=
set LIB=
set LIBPATH=
set CC=
set CXX=
set LD=
set AS=
set CFLAGS=
set CPPFLAGS=
set LDFLAGS=
set COLLECT_GCC=
set COLLECT_LTO_WRAPPER=
set GCC_SPECS=
set SITE=
set PHASE=inputs
ver >nul
if not exist probe.c goto fail
if not exist %COMPACT%\lmx.exe goto fail
if not exist %COMPACT%\lmx.dll goto fail
if not exist %FULLDIR%\static.rsp goto fail
if not exist %MIRROR%\modules.lmx goto fail
if exist %WORK%\NUL goto fail
md %WORK%
if errorlevel 1 goto fail
copy /b probe.c %WORK%\probe.c >nul
if errorlevel 1 goto fail
set SITE=%WORK%\first
:install
set PATH=%SYSPATH%
set PHASE=new-installation
echo Testing %SITE%
md %SITE%
if errorlevel 1 goto fail
md %SITE%\tmp
if errorlevel 1 goto fail
set TEMP=%SITE%\tmp
set TMP=%TEMP%
set TMPDIR=%TEMP%
set GCCROOT=%SITE%\data\modules\gcc@%VERSION%
set OUTPUT=%SITE%\out
copy /b %COMPACT%\lmx.exe %SITE%\lmx.exe >nul
if errorlevel 1 goto fail
copy /b %COMPACT%\lmx.dll %SITE%\lmx.dll >nul
if errorlevel 1 goto fail
pushd %SITE%
if errorlevel 1 goto fail
set PHASE=compact
if exist data\NUL goto failed
lmx.exe check >compact.log 2>&1
if errorlevel 1 goto failed
if not errorlevel 0 goto failed
set PHASE=signed-mirror
lmx.exe install list --from %MIRROR% --yes >list.log 2>&1
if errorlevel 1 goto failed
if not errorlevel 0 goto failed
if exist %GCCROOT%\NUL goto failed
lmx.exe install add gcc %VERSION% --from %MIRROR% --yes >install.log 2>&1
if errorlevel 1 goto failed
if not errorlevel 0 goto failed
if not exist %GCCROOT%\.lmx-installed goto failed
if not exist %GCCROOT%\bin\gcc.exe goto failed
if not exist %GCCROOT%\check.cmd goto failed
type install.log
set PHASE=compiler
set PATH=%GCCROOT%\bin;%SYSPATH%
set DRIVER=%GCCROOT%\bin\gcc.exe
%DRIVER% --version >compiler.log 2>&1
if errorlevel 1 goto failed
%DRIVER% -print-prog-name=cc1 >paths.txt
%DRIVER% -print-prog-name=collect2 >>paths.txt
%DRIVER% -print-prog-name=as >>paths.txt
%DRIVER% -print-prog-name=ld >>paths.txt
%DRIVER% -print-file-name=crt2.o >>paths.txt
%DRIVER% -print-file-name=dllcrt2.o >>paths.txt
%DRIVER% -print-file-name=libgcc.a >>paths.txt
%DRIVER% -print-file-name=libwinpthread.a >>paths.txt
%DRIVER% -print-file-name=libatomic.a >>paths.txt
%DRIVER% -std=gnu99 -Os -march=i686 -static -static-libgcc -s -mconsole -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 %WORK%\probe.c -o probe.exe -ladvapi32 >>compiler.log 2>&1
if errorlevel 1 goto failed
if not errorlevel 0 goto failed
set PHASE=guest-and-tool-paths
probe.exe %GCCROOT% %MIRROR%\modules.lmx %VERSION% >probe.log 2>&1
if errorlevel 1 goto failed
if not errorlevel 0 goto failed
type probe.log
set PHASE=kit-check
md %OUTPUT%
if errorlevel 1 goto failed
cd %GCCROOT%
if errorlevel 1 goto failed
setlocal
call %GCCROOT%\check.cmd %FULLDIR% %OUTPUT% >%SITE%\check.log 2>&1
if errorlevel 1 goto kitfail
if not errorlevel 0 goto kitfail
endlocal
popd
type %SITE%\check.log
echo PASS %SITE% >%SITE%\passed.txt
if "%SITE%"=="%WORK%\other\second" goto success
md %WORK%\other
if errorlevel 1 goto fail
set SITE=%WORK%\other\second
goto install
:success
echo PASS NT4 SP6a two independent installs of GCC %VERSION% >%WORK%\passed.txt
type %WORK%\passed.txt
endlocal
exit /b 0
:kitfail
endlocal
:failed
popd
:fail
echo FAIL %PHASE% %SITE%
endlocal
exit /b 1
:usage
echo Usage: run.cmd COMPACT FULLDIR MIRROR NEW_WORK [VERSION]
endlocal
exit /b 2
