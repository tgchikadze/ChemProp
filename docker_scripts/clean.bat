@echo off
echo Cleaning up Docker resources...
echo.

echo Stopping containers...
docker-compose down

echo.
echo Removing unused images...
docker image prune -f

echo.
echo Removing unused containers...
docker container prune -f

echo.
echo Removing unused volumes...
docker volume prune -f

echo.
echo ✅ Docker cleanup completed!
echo.
pause





