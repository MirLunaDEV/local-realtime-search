@echo off
setlocal

title LM Studio Local Realtime Search
cd /d "%~dp0"

set "MODE_ARG="
if /I "%~1"=="api" set "MODE_ARG=-Api"

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\start_local_realtime_search.ps1" %MODE_ARG%
set "EXIT_CODE=%ERRORLEVEL%"

echo.
if not "%EXIT_CODE%"=="0" (
    echo Startup failed. Review the message above, then press any key to close.
    pause >nul
) else (
    echo Startup complete. This window will close in 4 seconds.
    powershell.exe -NoLogo -NoProfile -Command "Start-Sleep -Seconds 4"
)

exit /b %EXIT_CODE%
