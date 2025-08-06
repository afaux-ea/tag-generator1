@echo off
echo Building Tag Generator executable...
echo.

REM Clean previous builds
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"

REM Build the executable
pyinstaller --clean tag_generator.spec

echo.
echo Build complete! Executable is in the dist folder.
echo.
pause 