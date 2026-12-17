@echo off
pushd "%~dp0" || exit /b 1
where py >nul 2>nul
if errorlevel 1 (
  python installer.py install %*
) else (
  py -3 installer.py install %*
)
set "status=%errorlevel%"
popd
pause
exit /b %status%
