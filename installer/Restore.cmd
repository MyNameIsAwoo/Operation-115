@echo off
pushd "%~dp0" || exit /b 1
where py >nul 2>nul
if errorlevel 1 (
  python installer.py restore %*
) else (
  py -3 installer.py restore %*
)
set "status=%errorlevel%"
popd
pause
exit /b %status%
