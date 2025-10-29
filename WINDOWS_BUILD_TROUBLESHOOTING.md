# Windows Build Troubleshooting Guide

**Error you encountered:** "The system cannot find the path specified. ERROR: Failed to activate virtual environment"

This guide will help you fix this and other common build issues.

---

## Quick Fix: Use Simple Build Script

If you're getting virtual environment errors, use the simpler build script:

```cmd
build_exe_simple.bat
```

This installs dependencies globally instead of in a virtual environment and is more reliable on Windows.

---

## Detailed Solutions

### Error: "Failed to activate virtual environment"

**Cause:** Virtual environment path issues or incomplete venv creation

**Solutions (try in order):**

#### Solution 1: Delete venv and retry
```cmd
rmdir /s /q venv
build_exe.bat
```

#### Solution 2: Use simple build script
```cmd
build_exe_simple.bat
```

#### Solution 3: Manual build process
```cmd
# Install dependencies globally
pip install -r requirements-exe.txt

# Clean old builds
rmdir /s /q build
rmdir /s /q dist

# Build
pyinstaller ShiftHandoverApp.spec
```

---

### Error: "Python is not installed or not in PATH"

**Cause:** Python not installed or not added to system PATH

**Solution:**
1. Download Python 3.11+ from https://www.python.org/downloads/
2. Run installer
3. **IMPORTANT:** Check "Add Python to PATH" checkbox
4. Complete installation
5. Open NEW Command Prompt window
6. Verify: `python --version`

---

### Error: "GTK path not found" (during build)

**Cause:** GTK3 not installed or wrong path in spec file

**Solution:**

#### Step 1: Install GTK3
1. Download from: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases
2. Install to `C:\GTK3` (default recommended)
3. Verify: `dir C:\GTK3\bin\*.dll` should show many DLL files

#### Step 2: Update spec file
1. Open `ShiftHandoverApp.spec` in Notepad
2. Find line 33:
   ```python
   gtk_path = 'C:/GTK3'  # Update this path if needed
   ```
3. Update to your GTK installation path (use forward slashes `/`)
4. Save file
5. Run build script again

---

### Error: "pip is not recognized"

**Cause:** pip not installed or not in PATH

**Solution:**
```cmd
python -m ensurepip --upgrade
python -m pip install --upgrade pip
```

---

### Error: "pyinstaller: command not found"

**Cause:** PyInstaller not installed

**Solution:**
```cmd
pip install pyinstaller==6.3.0
```

---

### Error: Antivirus blocks build

**Cause:** Antivirus software blocks PyInstaller

**Solution:**
1. Temporarily disable antivirus
2. Run build script
3. Re-enable antivirus
4. Add exception for:
   - `C:\path\to\small_project\dist\`
   - `C:\path\to\small_project\build\`

---

### Error: "Permission denied" during build

**Solutions:**

#### Solution 1: Run as Administrator
1. Right-click Command Prompt
2. Select "Run as administrator"
3. Navigate to project folder
4. Run build script

#### Solution 2: Check folder permissions
1. Right-click project folder
2. Properties → Security tab
3. Ensure your user has Full Control

---

## Step-by-Step Manual Build (If Scripts Fail)

If both batch scripts fail, build manually:

### 1. Install Python
```cmd
python --version
```
Should show Python 3.11 or higher

### 2. Install GTK3
```cmd
dir C:\GTK3\bin
```
Should list DLL files

### 3. Update spec file
Edit `ShiftHandoverApp.spec` line 33 with your GTK path

### 4. Install dependencies
```cmd
pip install fastapi==0.109.0
pip install uvicorn[standard]==0.27.0
pip install weasyprint==60.2
pip install "pydyf>=0.9.0,<0.11.0"
pip install jinja2==3.1.3
pip install python-multipart==0.0.6
pip install pydantic==2.5.3
pip install pydantic-settings==2.1.0
pip install sqlalchemy==2.0.25
pip install python-dotenv==1.0.0
pip install pyinstaller==6.3.0
pip install requests==2.31.0
pip install pillow==10.2.0
```

### 5. Clean old builds
```cmd
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
```

### 6. Build
```cmd
pyinstaller ShiftHandoverApp.spec
```

### 7. Test
```cmd
cd dist\ShiftHandoverApp
ShiftHandoverApp.exe
```

---

## Verification Checklist

Before building, verify:

- [ ] Python 3.11+ installed: `python --version`
- [ ] pip works: `pip --version`
- [ ] GTK3 installed: `dir C:\GTK3\bin\*.dll`
- [ ] In correct directory: `dir launcher.py` (should exist)
- [ ] spec file correct: Open `ShiftHandoverApp.spec`, check GTK path line 33

---

## Which Build Script to Use?

### Use `build_exe.bat` if:
- You want isolated environment (recommended for development)
- You have a clean system
- Virtual environment creation works

### Use `build_exe_simple.bat` if:
- `build_exe.bat` fails with venv errors (YOUR CASE)
- You're okay with global package installation
- You want simpler, more reliable process

### Manual build if:
- Both scripts fail
- You need full control
- Debugging specific issues

---

## Getting More Help

### Check these first:
1. Error messages in console (read carefully!)
2. Python version: `python --version`
3. Current directory: `cd` (should be in small_project)
4. GTK installation: `dir C:\GTK3`

### Common patterns:
- **Path errors** → Use simple build script
- **Permission errors** → Run as administrator
- **GTK errors** → Update spec file, verify GTK installed
- **Import errors** → Install dependencies manually

---

## Your Specific Error Fix

**Error:** "The system cannot find the path specified. ERROR: Failed to activate virtual environment"

**Recommended Solution:**
```cmd
# Use the simple build script instead
build_exe_simple.bat
```

This will:
1. ✅ Skip virtual environment (avoids your error)
2. ✅ Install dependencies globally
3. ✅ Build the executable
4. ✅ Should complete successfully

**Expected output:**
```
Checking Python installation...
Python 3.12.0 (or your version)

Upgrading pip...
...

Installing dependencies globally...
...

Building executable with PyInstaller...
...

BUILD SUCCESSFUL!
```

Then navigate to `dist\ShiftHandoverApp\` and run `ShiftHandoverApp.exe`

---

## After Successful Build

1. Test the executable thoroughly
2. Check all features work (form, signatures, PDF generation)
3. Create distribution zip:
   ```cmd
   cd dist
   powershell Compress-Archive -Path ShiftHandoverApp -DestinationPath ShiftHandoverApp-v1.0.zip
   ```
4. Share the zip file with end users

---

## Still Having Issues?

1. Copy the FULL error message
2. Note which script you used
3. Check:
   - Python version: `python --version`
   - Current directory: `cd`
   - GTK location: `dir C:\GTK3`
4. Try the manual build process above

---

Last updated: 2025-10-29
