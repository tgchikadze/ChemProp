@echo off
echo Building ChemProp Docker container...
echo.

echo Step 1: Building the Docker image...
docker build -t chemprop-project:latest .

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✅ Docker image built successfully!
    echo.
    echo Available commands:
    echo   docker run -it chemprop-project:latest
    echo   docker-compose up
    echo   docker-compose up -d
) else (
    echo.
    echo ❌ Docker build failed!
    echo Please check the error messages above.
)

echo.
pause





