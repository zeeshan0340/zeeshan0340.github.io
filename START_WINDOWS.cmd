@echo off
setlocal
title Zeeshan Hassan - Developer portfolio
pushd "%~dp0"
where py >nul 2>&1
if not errorlevel 1 (
  py -3 -I -c "import sys; sys.exit(0 if sys.version_info[:2] >= (3,10) else 1)" >nul 2>&1
  if not errorlevel 1 goto installedpy
)
where python >nul 2>&1
if not errorlevel 1 (
  python -I -c "import sys; sys.exit(0 if sys.version_info[:2] >= (3,10) else 1)" >nul 2>&1
  if not errorlevel 1 goto installedpython
)
echo Python 3.10 or newer was not detected. Opening the offline portfolio.
start "" "Zeeshan_Portfolio.html"
goto done
:installedpy
py -3 -I "source\run.py"
goto result
:installedpython
python -I "source\run.py"
:result
if errorlevel 1 (
 echo The app stopped. You can still open Zeeshan_Portfolio.html in a browser.
 pause
)
:done
popd
endlocal
