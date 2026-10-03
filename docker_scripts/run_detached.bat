@echo off
echo Starting ChemProp Docker container in background...
echo.

echo Starting container with docker-compose (detached mode)...
docker-compose up -d

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✅ Container started successfully in background!
    echo.
    echo To view logs: docker-compose logs -f
    echo To stop: docker-compose down
    echo To access container: docker-compose exec chemprop bash
) else (
    echo.
    echo ❌ Failed to start container!
)

echo.
pause





