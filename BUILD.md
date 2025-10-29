# Building Windows EXE - Step-by-Step Guide

This guide explains how to build a standalone Windows .exe file for the Shift Handover PDF Generator.

---

## Prerequisites

### 1. Windows Operating System
- Windows 10 or Windows 11 (64-bit)
- Admin rights for GTK installation

### 2. Python Installation
- Python 3.11 or higher
- Download from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"

### 3. GTK3 Runtime for Windows
GTK3 is required for WeasyPrint (PDF generation library).

**Installation Steps:**
1. Download GTK3-Runtime-Win64 installer from:
   https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases

2. Run the installer

3. Install to `C:\GTK3` (or note your custom path)

4. Verify installation:
   ```
   dir C:\GTK3\bin\*.dll
   ```
   You should see many .dll files (cairo, pango, etc.)

---

## Build Steps

### IMPORTANT: Choose Your Build Method

**If you get virtual environment errors**, use the simple build script:
```cmd
build_exe_simple.bat
```

**For isolated environment** (recommended if no errors):
```cmd
build_exe.bat
```

See `FIX_VENV_ERROR.txt` if you encounter activation errors.

---

### Step 1: Prepare Source Files

If you're transferring from Linux/WSL:
1. Copy the entire `small_project` folder to Windows
2. Ensure all files are present:
   - `launcher.py`
   - `ShiftHandoverApp.spec`
   - `build_exe.bat`
   - `build_exe_simple.bat` (alternative)
   - `requirements-exe.txt`
   - `backend/` folder
   - `frontend/` folder

### Step 2: Update GTK Path (If Needed)

If you installed GTK to a different location than `C:\GTK3`:

1. Open `ShiftHandoverApp.spec` in a text editor
2. Find line 33:
   ```python
   gtk_path = 'C:/GTK3'  # Change this to your GTK installation path
   ```
3. Update to your GTK installation path
4. Save the file

### Step 3: Run Build Script

1. Open Command Prompt or PowerShell

2. Navigate to project directory:
   ```cmd
   cd C:\path\to\small_project
   ```

3. Run the build script:
   ```cmd
   build_exe.bat
   ```

4. Wait 5-10 minutes for the build to complete

### Step 4: Test the EXE

1. Navigate to the dist folder:
   ```cmd
   cd dist\ShiftHandoverApp
   ```

2. Double-click `ShiftHandoverApp.exe`

3. You should see:
   - Console window with "Starting server..." message
   - Browser automatically opens to http://127.0.0.1:8000
   - The shift handover form loads

4. Test key features:
   - Fill out the form
   - Draw signatures
   - Generate PDF
   - Save a draft

---

## Build Output

### Successful Build

You'll see this structure:
```
small_project/
├── dist/
│   └── ShiftHandoverApp/
│       ├── ShiftHandoverApp.exe  ← Main executable
│       ├── _internal/             ← Bundled dependencies
│       ├── frontend/              ← Web interface files
│       ├── templates/             ← PDF templates
│       └── (many other files)
```

### EXE Size
- Expected size: 120-150 MB
- Size breakdown:
  - GTK libraries: ~40 MB
  - Python runtime: ~30 MB
  - Application code: ~20 MB
  - Dependencies: ~30 MB

---

## Troubleshooting

### Build Error: "GTK path not found"

**Problem:** PyInstaller can't find GTK libraries

**Solution:**
1. Verify GTK is installed: `dir C:\GTK3\bin`
2. Update gtk_path in `ShiftHandoverApp.spec`
3. Rebuild

### Build Error: "Module not found"

**Problem:** Missing Python dependencies

**Solution:**
```cmd
venv\Scripts\activate
pip install -r requirements-exe.txt
```

### Build Error: "Permission denied"

**Problem:** Antivirus blocking PyInstaller

**Solution:**
1. Temporarily disable antivirus
2. Or add exception for PyInstaller
3. Rebuild

### Runtime Error: "PDF generation failed"

**Problem:** GTK DLLs not bundled correctly

**Solution:**
1. Check `dist\ShiftHandoverApp\_internal\gtk3_runtime\bin` exists
2. Verify DLLs present: cairo.dll, pango.dll, etc.
3. If missing, check gtk_path in spec file

### Runtime Error: "Port 8000 already in use"

**Problem:** Another application using port 8000

**Solution:**
1. Close other applications
2. Or change port in `backend/main.py` (line 73)
3. Rebuild

---

## Advanced Options

### Hide Console Window

For production builds, hide the console window:

1. Open `ShiftHandoverApp.spec`
2. Find line 124:
   ```python
   console=True,  # Set to False to hide console window
   ```
3. Change to:
   ```python
   console=False,
   ```
4. Rebuild

**Note:** Debugging is harder with hidden console. Keep True during testing.

### Add Custom Icon

1. Create or download a 256x256 .ico file
2. Save as `icon.ico` in project root
3. Open `ShiftHandoverApp.spec`
4. Find line 129:
   ```python
   # icon='icon.ico',  # Uncomment and add your icon file
   ```
5. Uncomment:
   ```python
   icon='icon.ico',
   ```
6. Rebuild

### Reduce EXE Size

1. Open `ShiftHandoverApp.spec`
2. Add more packages to excludes list (line 103):
   ```python
   excludes=[
       'tkinter',
       'matplotlib',
       'numpy',
       'pandas',
       'test',  # Add this
       'email',  # Add this
       'xml',    # Add this
   ],
   ```
3. Rebuild

---

## Distribution

### Creating Distribution Package

1. After successful build, navigate to:
   ```
   dist\ShiftHandoverApp\
   ```

2. Zip the entire folder:
   ```cmd
   powershell Compress-Archive -Path dist\ShiftHandoverApp -DestinationPath ShiftHandoverApp-v1.0.zip
   ```

3. Share `ShiftHandoverApp-v1.0.zip` with users

### Installation for End Users

Users should:
1. Download the zip file
2. Extract to any location (e.g., `C:\ShiftHandover`)
3. Double-click `ShiftHandoverApp.exe`
4. Browser opens automatically

**No Python or additional software required!**

---

## Testing Checklist

Before distributing, test on a clean Windows machine:

- [ ] Extract zip to fresh location
- [ ] Double-click .exe (no errors)
- [ ] Server starts (< 10 seconds)
- [ ] Browser opens automatically
- [ ] All form fields work
- [ ] Signature capture works
- [ ] PDF generates successfully
- [ ] PDF contains all data correctly
- [ ] Draft save/load works
- [ ] Database persists between runs
- [ ] No console errors

---

## Next Steps

After successful build:

1. Read [DISTRIBUTION.md](DISTRIBUTION.md) for user guide
2. Test thoroughly on clean Windows VM
3. Create installer (optional) using NSIS
4. Consider code signing ($200) to avoid SmartScreen warnings
5. Set up update mechanism for future versions

---

## Getting Help

If you encounter issues:

1. Check error messages in console
2. Review [Troubleshooting](#troubleshooting) section
3. Check PyInstaller logs in `build\ShiftHandoverApp\`
4. Search PyInstaller issues: https://github.com/pyinstaller/pyinstaller/issues
5. Ask for help with full error message

---

## Build Environment

Tested with:
- Python 3.12.0
- PyInstaller 6.3.0
- Windows 10 21H2
- GTK3 Runtime 3.24.31

---

Last updated: 2025-10-29
