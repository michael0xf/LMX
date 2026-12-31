@echo off
set DJGPP=C:\DJ\djgpp.env
set PATH=C:\DJ\BIN;%PATH%
set TEMP=C:\TEMP
set TMP=C:\TEMP
set TMPDIR=C:\TEMP
set LFN=n
C:
cd \TOOL
if exist threads.o goto kernel
gcc -march=i386 -O0 -I. -c threads.c -o threads.o
if errorlevel 1 goto error
echo Reboot FreeDOS and run C:\BUILD.BAT again to build the kernel.
goto end
:kernel
gcc -v -I. -march=i386 -O0 -std=gnu99 -fsanitize-coverage=trace-pc -include platform.h lmx.c threads.o -s -o lmx.exe -lemu
if errorlevel 1 goto error
echo Built C:\TOOL\LMX.EXE. Reboot before starting the Tool.
goto end
:error
echo Build failed
:end
