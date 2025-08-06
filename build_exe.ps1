Write-Host "Building Tag Generator executable..." -ForegroundColor Green
Write-Host ""

# Clean previous builds
if (Test-Path "build") { Remove-Item -Recurse -Force "build" }
if (Test-Path "dist") { Remove-Item -Recurse -Force "dist" }

# Build the executable
pyinstaller --clean tag_generator.spec

Write-Host ""
Write-Host "Build complete! Executable is in the dist folder." -ForegroundColor Green
Write-Host ""
Read-Host "Press Enter to continue" 