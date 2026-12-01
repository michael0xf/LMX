@echo off
setlocal
set "LMX_DEV_ROOT=%~dp0..\.."
set "LMX_DEV_EXE=%LMX_DEV_ROOT%\build2\lmx_dev\native\lmx-dev.exe"
if not exist "%LMX_DEV_EXE%" (
  echo Build lmx-dev.exe as described in tools\lmx_dev\native\README.md. 1>&2
  exit /b 2
)
"%LMX_DEV_EXE%" --root "%LMX_DEV_ROOT%" serve
exit /b %errorlevel%
