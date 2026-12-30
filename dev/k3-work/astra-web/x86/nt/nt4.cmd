@echo off
setlocal
cd /d "%~dp0"
if not exist lmx.raw goto missing
if "%~1"=="" goto run
if not exist "%~1" goto usage
if not exist nt4.raw (
    qemu-img.exe create -f raw nt4.raw 2G
    if errorlevel 1 exit /b 1
)
call :vm -boot once=d,order=c -cdrom "%~f1"
exit /b %errorlevel%
:run
if not exist nt4.raw goto usage
call :vm -boot order=c
exit /b %errorlevel%
:vm
qemu-system-i386.exe -machine pc,acpi=off,usb=off -cpu pentium2 -smp 1 -m 256 -vga cirrus -nic none -drive file=nt4.raw,format=raw,if=ide,index=0 -drive file=lmx.raw,format=raw,if=ide,index=1 %*
exit /b %errorlevel%
:missing
echo Missing lmx.raw test disk.
exit /b 1
:usage
echo First run: nt4.cmd "path to your bootable NT 4.0 x86 ISO"
echo Later: nt4.cmd
exit /b 2
