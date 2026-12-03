@echo off
setlocal EnableExtensions DisableDelayedExpansion
cd /d "%~dp0"
title DevOps Foundation Lab Setup
echo === Optional Foundation Lab Setup (Ubuntu WSL) ===
echo This installs basic Linux packages only. Docker and other tools are installed later.
where wsl.exe >nul 2>&1
if errorlevel 1 goto install_wsl
wsl -d Ubuntu -- true
if errorlevel 1 goto install_wsl
choice /c YN /n /m "Install basic packages and prepare a Linux lab copy? [Y/N] "
if errorlevel 2 exit /b 0
wsl -d Ubuntu --cd "%CD%" -- bash -lc "bash ./setup-labs.sh"
if errorlevel 1 goto failed
echo Lab location inside Ubuntu: ~/devops-zero-to-hero
echo Open Ubuntu and run: cd ~/devops-zero-to-hero
pause
exit /b 0
:install_wsl
echo Ubuntu WSL is not ready. Installation may require administrator permission and a restart.
choice /c YN /n /m "Open official WSL installation instructions? [Y/N] "
if not errorlevel 2 start "" "https://learn.microsoft.com/windows/wsl/install"
echo After installing Ubuntu and creating its Linux user, run this file again.
pause
exit /b 1
:failed
echo Setup did not finish. Check Ubuntu, internet access, and the error above.
pause
exit /b 1
