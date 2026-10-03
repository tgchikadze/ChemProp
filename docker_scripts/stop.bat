@echo off
echo Stopping ChemProp Docker containers...
echo.

echo Stopping and removing containers...
docker-compose down

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✅ Containers stopped successfully!
) else (
    echo.
    echo ❌ Failed to stop containers!
)

echo.
pause





