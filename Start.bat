@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0"
title DevOps Zero to Hero
echo === DevOps Zero to Hero ===
call :find_python
if defined PY_EXE goto run
echo Python 3.10 or newer is required.
where winget.exe >nul 2>&1
if errorlevel 1 goto manual
choice /c YN /n /m "Install Python 3.14 using Windows Package Manager? [Y/N] "
if errorlevel 2 goto manual
winget install --id Python.Python.3.14 --exact --source winget --scope user --accept-package-agreements --accept-source-agreements
if errorlevel 1 goto manual
call :find_python
if not defined PY_EXE (
    echo Installation finished but Python is not visible in this session.
    echo Close this window and double-click Start.bat again.
    pause
    exit /b 1
)
:run
echo Opening the course. Keep this window open while learning.
"%PY_EXE%" %PY_ARGS% app.py --open-browser --auto-port
if errorlevel 1 (
    echo Course could not start. See the error above.
    pause
    exit /b 1
)
exit /b 0
:manual
echo Install Python 3.10 or newer from https://www.python.org/downloads/windows/
echo Then double-click Start.bat again. No pip packages are needed.
choice /c YN /n /m "Open the Python download page? [Y/N] "
if not errorlevel 2 start "" "https://www.python.org/downloads/windows/"
exit /b 1
:find_python
set "PY_EXE="
set "PY_ARGS="
for /f "delims=" %%P in ('where py.exe 2^>nul') do if not defined PY_EXE call :probe "%%P" -3
if not defined PY_EXE if exist "%LOCALAPPDATA%\Programs\Python\Python314\python.exe" call :probe "%LOCALAPPDATA%\Programs\Python\Python314\python.exe"
for /f "delims=" %%P in ('where python.exe 2^>nul') do if not defined PY_EXE call :probe "%%P"
exit /b 0
:probe
rem Avoid unconfigured Microsoft Store execution aliases.
if /i "%~dp1"=="%LOCALAPPDATA%\Microsoft\WindowsApps\" exit /b 1
"%~1" %~2 -c "import sys,sqlite3; sys.exit(0 if sys.version_info >= (3,10) else 1)" >nul 2>&1
if errorlevel 1 exit /b 1
set "PY_EXE=%~1"
set "PY_ARGS=%~2"
exit /b 0
