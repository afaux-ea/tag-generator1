# Packaging Guide - Tag Generator

This guide explains how to package the Tag Generator application into a standalone executable (.exe) file for distribution.

## Overview

The application uses **PyInstaller** to create a single executable file that includes:
- All Python dependencies (PyQt5, pandas, openpyxl, etc.)
- Application images (EA.png and tag_icon.ico)
- All source code modules

## Prerequisites

1. **Python Environment**: Make sure you have all dependencies installed:
   ```bash
   pip install -r requirements.txt
   pip install pyinstaller
   ```

2. **Images**: Ensure the following images are in `src/images/`:
   - `EA.png` - Embedded in the GUI header
   - `tag_icon.ico` - Application icon

## Packaging Process

### Option 1: Using the Spec File (Recommended)

1. **Run the build script**:
   ```powershell
   .\build_exe.ps1
   ```
   
   Or using batch:
   ```cmd
   build_exe.bat
   ```

2. **Manual build** (if needed):
   ```bash
   pyinstaller --clean tag_generator.spec
   ```

### Option 2: Direct PyInstaller Command

```bash
pyinstaller --onefile --windowed --icon=src/images/tag_icon.ico --add-data "src/images/EA.png;src/images" --add-data "src/images/tag_icon.ico;src/images" main.py
```

## Output

After successful packaging, you'll find:
- `dist/Tag Generator.exe` - The standalone executable
- `build/` - Temporary build files (can be deleted)
- `Tag Generator.spec` - PyInstaller configuration file

## Image Handling

### ✅ What Works Automatically

1. **Application Icon**: The `tag_icon.ico` file is automatically set as the executable icon
2. **Embedded Images**: Both `EA.png` and `tag_icon.ico` are properly embedded and accessible at runtime

### 🔧 How Images Are Handled

The spec file includes:
```python
datas=[
    ('src/images/EA.png', 'src/images'),
    ('src/images/tag_icon.ico', 'src/images'),
],
```

This ensures that:
- Images are copied to the correct relative paths in the executable
- The existing code paths work without modification
- Both images are accessible when the application runs

## Distribution

### Single File Distribution
The `Tag Generator.exe` file is completely self-contained and can be distributed as a single file. Users don't need:
- Python installed
- Any dependencies installed
- The source code

### File Size
- The executable is approximately **129MB**
- This includes all Python libraries, PyQt5, pandas, and other dependencies
- The size is normal for PyQt5 applications

## Troubleshooting

### Common Issues

1. **Missing Images**: If images don't appear, check that the paths in the spec file match your actual file structure

2. **Import Errors**: If you get import errors, add missing modules to the `hiddenimports` list in the spec file

3. **Large File Size**: This is normal for PyQt5 applications. The executable includes the entire Python runtime and all dependencies

### Testing the Executable

1. **Test on the same machine**:
   ```bash
   .\dist\"Tag Generator.exe"
   ```

2. **Test on a clean machine** (without Python installed) to ensure it's truly standalone

## Customization

### Modifying the Spec File

The `tag_generator.spec` file can be customized for:
- Different executable names
- Additional data files
- Different icon files
- Console vs. windowed mode

### Adding More Resources

To add additional files (images, data files, etc.):
1. Add them to the `datas` list in the spec file
2. Rebuild using the spec file

## Best Practices

1. **Always test** the executable on a clean machine
2. **Keep the spec file** for future builds
3. **Version your builds** by including version numbers in the executable name
4. **Document any changes** to the packaging process

## File Structure After Packaging

```
tag-generator/
├── main.py
├── tag_generator.spec          # PyInstaller configuration
├── build_exe.ps1              # PowerShell build script
├── build_exe.bat              # Batch build script
├── dist/
│   └── Tag Generator.exe      # Final executable
├── build/                     # Temporary files (can be deleted)
└── src/
    └── images/
        ├── EA.png            # Embedded in GUI
        └── tag_icon.ico      # Application icon
``` 