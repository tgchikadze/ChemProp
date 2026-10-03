@echo off
echo Testing virtual environment...
call venv\Scripts\activate.bat
python test_environment.py
echo.
echo Environment test completed!
pause

