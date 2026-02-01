@echo off
echo ================================================
echo         Monitor Control - Quick Adjust
echo ================================================
echo.

set /p brightness="Enter Brightness (0-100): "
set /p contrast="Enter Contrast (0-100): "

echo.
echo Setting brightness to %brightness%%...
python "C:\Users\Vinay Bale\Documents\ObsidianVault\monitor.py" brightness %brightness%

echo Setting contrast to %contrast%%...
python "C:\Users\Vinay Bale\Documents\ObsidianVault\monitor.py" contrast %contrast%

echo.
echo Done!
pause
