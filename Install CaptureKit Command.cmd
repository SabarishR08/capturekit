@echo off
setlocal DisableDelayedExpansion
set "target=%USERPROFILE%\bin\capturekit.cmd"
if not exist "%USERPROFILE%\bin\" mkdir "%USERPROFILE%\bin\" || goto failed
set "candidate=%TEMP%\capturekit-%RANDOM%-%RANDOM%.cmd"
if exist "%candidate%" goto failed
> "%candidate%" (
    echo @echo off
    echo if /i "%%~1"=="--help" ^(
    echo     echo Usage: capturekit
    echo     echo Starts the CaptureKit local screen recorder.
    echo     exit /b 0
    echo ^)
    echo python -E "%~dp0launch.py" %%*
) || goto failed
if exist "%target%" (
    fc /b "%candidate%" "%target%" >nul
    if errorlevel 1 (
        echo An existing command at "%target%" was left intact.
        del "%candidate%"
        goto failed
    )
) else (
    copy /-y "%candidate%" "%target%" <nul >nul || goto failed
)
del "%candidate%"
echo Installed "%target%".
where.exe "$PATH:capturekit.cmd" | findstr.exe /i /l /x /c:"%target%" >nul
if errorlevel 1 (
    echo Add "%USERPROFILE%\bin" to your user PATH and open a new terminal.
) else (
    echo Type capturekit in Command Prompt.
)
if /i not "%~1"=="--quiet" pause
exit /b 0
:failed
echo Could not install "%target%".
if /i not "%~1"=="--quiet" pause
exit /b 1
