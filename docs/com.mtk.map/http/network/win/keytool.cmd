@echo off
setlocal
set "src=%~dp0"
set "headers=%src%..\..\..\..\..\third_party\lmx_c99_compact\vendor\libsodium\src\libsodium\include"
if "%CC%"=="" set "CC=tcc"
"%CC%" -municode -std=c99 -Werror -Wimplicit-function-declaration -I"%headers%" "%src%keytool.c" "%src%pins_advapi32.def" "%src%sodium.def" -o mix-keytool.exe
exit /b %errorlevel%
