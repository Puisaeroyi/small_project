# Windows Build Checklist

Quick reference for building the Shift Handover .exe on Windows.

---

## Pre-Build Checklist

### 1. Transfer Files to Windows
- [ ] Copy entire `small_project` folder to Windows PC
- [ ] Verify all files present (use file list below)

### 2. Install Prerequisites

**Python 3.11+**
- [ ] Download: https://www.python.org/downloads/
- [ ] During install: CHECK "Add Python to PATH"
- [ ] Verify: Open CMD and type `python --version`

**GTK3 Runtime**
- [ ] Download: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases
- [ ] Install to: `C:\GTK3` (recommended)
- [ ] Note your install path if different
- [ ] Verify: `dir C:\GTK3\bin\*.dll` should show many DLL files

### 3. Update GTK Path (If Needed)
- [ ] Open `ShiftHandoverApp.spec` in text editor
- [ ] Find line 33: `gtk_path = 'C:/GTK3'`
- [ ] Update if you installed GTK elsewhere
- [ ] Save file

---

## Build Process

### 1. Open Command Prompt
- [ ] Press `Win + R`
- [ ] Type `cmd` and press Enter

### 2. Navigate to Project
```cmd
cd C:\path\to\small_project
```
(Replace with your actual path)

### 3. Run Build Script
```cmd
build_exe.bat
```

### 4. Wait for Build
- [ ] Watch for error messages
- [ ] Expected time: 8-12 minutes
- [ ] Coffee break! ☕

---

## Post-Build Testing

### 1. Locate Executable
- [ ] Navigate to: `dist\ShiftHandoverApp\`
- [ ] Find: `ShiftHandoverApp.exe`
- [ ] Check size: Should be ~120-150 MB

### 2. First Run Test
- [ ] Double-click `ShiftHandoverApp.exe`
- [ ] Console window should appear (black window with text)
- [ ] Browser should open automatically to form
- [ ] Check console for errors (should see "Server started" message)

### 3. Feature Testing

**Basic Form**
- [ ] All form fields load correctly
- [ ] Date/time picker works
- [ ] Shift radio buttons work
- [ ] Can type in all text fields

**Dynamic Tables**
- [ ] "Add Incident" button adds rows
- [ ] "Remove" buttons work
- [ ] "Add Directive" button adds rows
- [ ] Can fill in all table cells

**Signatures**
- [ ] Can draw in Outgoing Operator signature box
- [ ] Can draw in Incoming Operator signature box
- [ ] "Clear" buttons work for both
- [ ] Signatures look smooth

**PDF Generation**
- [ ] Fill out all required fields (marked with *)
- [ ] Draw both signatures
- [ ] Click "Generate PDF" button
- [ ] PDF downloads to Downloads folder
- [ ] Open PDF and verify:
  - [ ] All form data present
  - [ ] Datetime shows as "October 29, 2025 at 06:05 AM" format
  - [ ] Section 6 shows operator names with signatures
  - [ ] Signatures visible and clear
  - [ ] PDF looks professional

**Database/Drafts**
- [ ] Click "Save Draft" button
- [ ] Note the Draft ID number
- [ ] Close application completely
- [ ] Reopen `ShiftHandoverApp.exe`
- [ ] Check `data\database.db` file exists

### 4. Persistence Test
- [ ] Close application (close browser and console)
- [ ] Navigate to `dist\ShiftHandoverApp\data\`
- [ ] Verify `database.db` file is there
- [ ] Reopen application
- [ ] Database should still work

---

## Common Issues & Quick Fixes

### Build Fails: "GTK path not found"
**Fix:** Update `gtk_path` in `ShiftHandoverApp.spec` line 33

### Build Fails: "Module not found"
**Fix:**
```cmd
venv\Scripts\activate
pip install -r requirements-exe.txt
```

### Build Fails: "Permission denied"
**Fix:** Temporarily disable antivirus, or run CMD as Administrator

### Runtime: "Port 8000 already in use"
**Fix:** Close all instances of the app, or restart computer

### Runtime: "PDF generation failed"
**Fix:** Check that `_internal\gtk3_runtime\bin\` folder has DLL files

### Browser doesn't open automatically
**Fix:** Manually go to `http://localhost:8000` in your browser

---

## Distribution Package

### Create Zip for End Users
```cmd
cd dist
powershell Compress-Archive -Path ShiftHandoverApp -DestinationPath ShiftHandoverApp-v1.0.zip
```

### What to Share
- [ ] `ShiftHandoverApp-v1.0.zip` (the executable package)
- [ ] `DISTRIBUTION.md` (user guide)

**Zip Size:**
- Compressed: ~50-60 MB
- Uncompressed: ~150-180 MB

---

## File Verification List

Before building, ensure these files exist:

**Build Files:**
- [ ] `launcher.py`
- [ ] `ShiftHandoverApp.spec`
- [ ] `build_exe.bat`
- [ ] `requirements-exe.txt`

**Backend:**
- [ ] `backend/main.py`
- [ ] `backend/database.py`
- [ ] `backend/config.py`
- [ ] `backend/models/form_model.py`
- [ ] `backend/routers/form_router.py`
- [ ] `backend/services/pdf_service.py`
- [ ] `backend/templates/pdf_template.html`
- [ ] `backend/templates/pdf_styles.css`

**Frontend:**
- [ ] `frontend/index.html`
- [ ] `frontend/css/styles.css`
- [ ] `frontend/js/form-handler.js`

**Documentation:**
- [ ] `BUILD.md`
- [ ] `DISTRIBUTION.md`
- [ ] `EXE_CONVERSION_SUMMARY.md`
- [ ] `README.md`

---

## Success Indicators

Build is successful when ALL of these are true:

1. ✅ `build_exe.bat` completes without errors
2. ✅ `dist\ShiftHandoverApp\ShiftHandoverApp.exe` exists
3. ✅ Double-clicking exe opens console window
4. ✅ Browser opens automatically to form
5. ✅ All form features work correctly
6. ✅ PDF generates with correct formatting
7. ✅ Signatures appear in PDF
8. ✅ Database persists between runs
9. ✅ No error messages in console during normal use

---

## Quick Command Reference

**Navigate to project:**
```cmd
cd C:\path\to\small_project
```

**Build:**
```cmd
build_exe.bat
```

**Test:**
```cmd
cd dist\ShiftHandoverApp
ShiftHandoverApp.exe
```

**Create distribution zip:**
```cmd
cd dist
powershell Compress-Archive -Path ShiftHandoverApp -DestinationPath ShiftHandoverApp-v1.0.zip
```

**Kill stuck process:**
```cmd
taskkill /F /IM ShiftHandoverApp.exe
```

---

## For Detailed Help

- **Build issues:** See `BUILD.md`
- **Usage questions:** See `DISTRIBUTION.md`
- **Technical details:** See `EXE_CONVERSION_SUMMARY.md`

---

**Estimated Total Time:**
- Prerequisites: 30 minutes
- First build: 10 minutes
- Testing: 30 minutes
- **Total: ~1-2 hours**

---

**Good luck with your build!** 🚀

Last updated: 2025-10-29
