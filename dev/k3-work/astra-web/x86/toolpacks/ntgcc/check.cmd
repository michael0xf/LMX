@echo off
setlocal
set RESULT=NUL
set LANG=C
set LC_ALL=C
if "%GCCROOT%"=="" goto fail
if "%2"=="" goto fail
set F=%1
set O=%2
set G=%GCCROOT%
set PATH=%G%\bin;%SystemRoot%\system32;%SystemRoot%
set GCC_EXEC_PREFIX=
set COMPILER_PATH=
set LIBRARY_PATH=
set CPATH=
set C_INCLUDE_PATH=
set INCLUDE=
set LIB=
set LIBPATH=
set TMP=%O%
set TEMP=%O%
set TMPDIR=%O%
set C=%G%\bin\gcc.exe
set R=%G%\lib\gcc\mingw32\4.7.2
set FLAGS=-std=gnu99 -march=i686 -Os -D_WIN32_WINNT=0x0400 -DWINVER=0x0400
set LINK=-static -static-libgcc -s -Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0,--no-insert-timestamp,--stack,67108864
if exist %O%\demo.exe goto fail
if exist %O%\lmx_full.dll goto fail
if exist %O%\kit.ok goto fail
if not exist %F%\support\tick.o goto fail
cd /d %O%
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%C% -v
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%C% %FLAGS% %G%\nt4\demo.c %LINK% -o demo.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
demo.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%C% %FLAGS% -DBUILD_DLL %G%\nt4\demo.c %LINK% -shared -Wl,--out-implib,demo.a -o demo.dll
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%C% %FLAGS% -DUSE_DLL %G%\nt4\demo.c demo.a %LINK% -o client.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
client.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
echo DLL client OK
%C% %FLAGS% %G%\nt4\sqlite.c %F%\liblmx_sqlite3.a %F%\support\tick.o %LINK% -o sqlite.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
sqlite.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%C% %FLAGS% %G%\nt4\threads.c %LINK% -lwinpthread -latomic -o threads.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
threads.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
mkdir check
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
copy /b %F%\check\probe.zip check\probe.zip
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
copy /b %F%\check\exports.txt check\exports.txt
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
cd /d %F%
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%C% %FLAGS% check\test.c @static.rsp -o %O%\static.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%G%\bin\ld.exe -L%R% -L%G%\lib %G%\lib\dllcrt2.o %R%\crtbegin.o %G%\nt4\full.def @%G%\nt4\full.rsp %R%\crtend.o --out-implib %O%\full.a -o %O%\lmx_full.dll
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
%C% %FLAGS% -DTEST_DLL check\test.c support\tick.o %O%\full.a %LINK% -o %O%\full.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
cd /d %O%
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
set STATIC_RESULT=FAIL
echo Running static.exe
static.exe
if errorlevel 1 goto dynamic
if not errorlevel 0 goto dynamic
set STATIC_RESULT=PASS
:dynamic
echo static.exe %STATIC_RESULT%
echo Running full.exe
full.exe
if errorlevel 1 goto fail
if not errorlevel 0 goto fail
if not "%STATIC_RESULT%"=="PASS" goto fail
echo PASS GCC 4.7.2 EXE DLL SQLite and LMX Full >%O%\kit.ok
if not exist %O%\kit.ok goto fail
set RESULT=%O%\kit.ok
goto finish
:fail
echo GCC kit test failed
:finish
rem NT 4.0 has no batch-only EXIT. FIND returns success only for a fresh report.
%SystemRoot%\system32\find.exe "PASS GCC 4.7.2 EXE DLL SQLite and LMX Full" <%RESULT%
