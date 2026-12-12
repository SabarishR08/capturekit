@echo off
setlocal
set "target=%USERPROFILE%\bin\capturekit.cmd"
if not exist "%USERPROFILE%\bin\" mkdir "%USERPROFILE%\bin\" || goto failed
> "%target%" (
    echo @echo off
    echo if /i "%%~1"=="--help" ^(
    echo     echo Usage: capturekit
    echo     echo Starts the CaptureKit local screen recorder.
    echo     exit /b 0
    echo ^)
    echo python -E "%~dp0launch.py" %%*
) || goto failed
pushd "%USERPROFILE%" || goto failed
where.exe capturekit | findstr.exe /i /l /x /c:"%target%" >nul || goto failed
call capturekit --help || goto failed
popd
echo Installed. Type capturekit in Command Prompt.
if /i not "%~1"=="--quiet" pause
exit /b 0
:failed
echo Could not install or verify "%target%". Check that your user bin folder is on PATH.
if /i not "%~1"=="--quiet" pause
exit /b 1
