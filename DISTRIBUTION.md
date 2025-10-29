# Shift Handover PDF Generator - User Guide

Simple, professional shift handover forms with digital signatures.

---

## For End Users

### Installation (First Time)

1. **Download** the `ShiftHandoverApp.zip` file

2. **Extract** the zip file to any folder on your computer
   - Example: `C:\ShiftHandover`
   - Or: `Documents\ShiftHandover`
   - Or: Desktop

3. **Double-click** `ShiftHandoverApp.exe`

4. **Wait** a few seconds (browser will open automatically)

5. **Start using** the shift handover form!

**That's it! No installation, no admin rights, no additional software needed.**

---

## How to Use

### Starting the Application

1. Navigate to the folder where you extracted the files

2. Double-click `ShiftHandoverApp.exe`

3. A black console window appears (this is normal)

4. Your web browser opens automatically to the form

5. If browser doesn't open, manually go to: `http://localhost:8000`

### Filling Out the Form

The form has 6 sections:

#### **General Information**
- Date & Time: Select current date/time
- Shift: Choose Morning, Afternoon, or Night
- Operator Names: Enter outgoing and incoming operator names

#### **1. System Status**
- VMS Server Status: Select Normal/Issue/Shutdown
- Cameras: Enter number online/offline
- List any cameras with issues
- Network Status: Select Stable/Unstable/Shutdown

#### **2. Current Incidents and Alerts**
- Click "+ Add Incident" to add rows
- Fill in: ID, Description, Priority, Status
- Add as many incidents as needed

#### **3. Client Directives & Special Requests**
- Click "+ Add Directive" to add rows
- Fill in: Client Name, Request Details, Due Date, Status

#### **4. Pending Tasks**
- List scheduled tasks
- List pending reports
- List other follow-up tasks

#### **5. Additional Notes**
- Special events (planned outages)
- Safety concerns
- Outgoing operator notes
- Incoming operator notes

#### **6. Confirmation**
- Draw outgoing operator signature with mouse/touchscreen
- Draw incoming operator signature
- Click "Clear" to redraw if needed

### Generating PDF

1. Fill out all required fields (marked with *)

2. Draw both signatures

3. Click **"Generate PDF"** button at bottom

4. PDF downloads automatically to your Downloads folder

5. File name format: `shift_handover_YYYYMMDD_HHMMSS.pdf`

### Saving a Draft

1. Fill out the form (doesn't need to be complete)

2. Click **"Save Draft"** button

3. Note the Draft ID shown (e.g., "Draft saved! ID: 5")

4. Use this ID to load draft later

### Loading a Draft

Currently done via API (future UI feature):
- Navigate to: `http://localhost:8000/api/load-draft/5` (replace 5 with your draft ID)

---

## Tips & Tricks

### Keyboard Shortcuts
- **Tab** - Move to next field
- **Shift+Tab** - Move to previous field
- **Enter** - Submit form (when Generate PDF button focused)

### Signature Quality
- Draw slowly for smooth lines
- Use larger movements for better capture
- Click "Clear" and redraw if unsatisfied

### Saving Time
- Save draft frequently during long shifts
- Copy/paste common notes between forms
- Keep browser tab open between handovers

---

## Troubleshooting

### Application Won't Start

**Problem:** Nothing happens when double-clicking .exe

**Solutions:**
- Check antivirus isn't blocking the file
- Right-click .exe → Properties → Unblock → Apply
- Run as administrator
- Reinstall by extracting zip again

### Browser Doesn't Open

**Problem:** Console appears but no browser

**Solutions:**
- Manually navigate to: `http://localhost:8000`
- Try different browser (Chrome, Firefox, Edge)
- Check browser isn't blocked by firewall

### "Port 8000 Already in Use" Error

**Problem:** Error message in console window

**Solutions:**
- Close other instances of the application
- Close programs using port 8000
- Restart computer
- Contact IT support

### PDF Generation Fails

**Problem:** Error when clicking "Generate PDF"

**Solutions:**
- Ensure all required fields filled (marked with *)
- Draw both signatures
- Check disk space available (need at least 10 MB)
- Try refreshing browser page (F5)

### Signatures Don't Appear in PDF

**Problem:** PDF shows blank signature boxes

**Solutions:**
- Clear your browser cache
- Redraw signatures
- Ensure you clicked inside signature box before drawing
- Try different browser

### Form Data Disappears

**Problem:** Entered data lost after browser refresh

**Solutions:**
- Use "Save Draft" button regularly
- Don't close browser during entry
- Keep console window open
- Future update will add auto-save

### Database Issues

**Problem:** "Database error" messages

**Solutions:**
- Check disk space
- Ensure "data" folder exists (created automatically)
- Check folder permissions
- Restart application

---

## Data Storage

### Where is Data Stored?

All data stored locally on your computer:

```
ShiftHandoverApp/
├── ShiftHandoverApp.exe
├── data/
│   └── database.db  ← Your drafts and form data
└── ...
```

### Backing Up Data

To backup your drafts:

1. Close the application

2. Copy the `data` folder to backup location

3. To restore: Replace `data` folder with backup

### Data Privacy

- **No internet required** - All data stays on your computer
- **No cloud sync** - Nothing sent to external servers
- **Local only** - Complete privacy and security

---

## Uninstalling

To remove the application:

1. Close the application (close browser and console window)

2. Delete the folder where you extracted the files

3. That's it! No registry entries, no hidden files

---

## System Requirements

### Minimum
- Windows 10 or 11 (64-bit)
- 200 MB disk space
- 2 GB RAM
- Any modern web browser

### Recommended
- Windows 11
- 500 MB free disk space
- 4 GB RAM
- Chrome or Edge browser

---

## Frequently Asked Questions

### Q: Do I need internet connection?
**A:** No, works completely offline.

### Q: Can multiple people use the same computer?
**A:** Yes, but only one at a time. Drafts are shared.

### Q: Can I use on Mac or Linux?
**A:** No, this version is Windows only.

### Q: Is it free?
**A:** Yes, completely free to use.

### Q: Can I customize the PDF layout?
**A:** Not in this version. Contact developer for custom versions.

### Q: How do I print the PDF?
**A:** Open the downloaded PDF and use File → Print.

### Q: Can I email the PDF automatically?
**A:** Not in this version. Save PDF then attach to email manually.

### Q: Where are generated PDFs saved?
**A:** To your browser's Downloads folder (usually C:\Users\YourName\Downloads)

### Q: Can I edit a PDF after generation?
**A:** No, PDFs are read-only. Fill form again to create new version.

### Q: Is my data encrypted?
**A:** Basic file system protection. Add encryption if handling sensitive data.

---

## Getting Help

If you need assistance:

1. Review this user guide thoroughly
2. Check [Troubleshooting](#troubleshooting) section
3. Consult with IT support
4. Contact application administrator

---

## Version Information

**Version:** 1.0.0
**Release Date:** 2025-10-29
**Platform:** Windows 10/11 (64-bit)

---

## Credits

Built with:
- Python & FastAPI
- WeasyPrint PDF engine
- HTML5 Signature Pad
- SQLite database

---

Last updated: 2025-10-29
