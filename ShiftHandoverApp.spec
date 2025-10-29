# -*- mode: python ; coding: utf-8 -*-
# PyInstaller spec file for Shift Handover PDF Generator

import sys
import os
from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs

block_cipher = None

# Collect data files for packages
weasyprint_datas = collect_data_files('weasyprint')
cairocffi_datas = collect_data_files('cairocffi')
tinycss2_datas = collect_data_files('tinycss2')
cssselect2_datas = collect_data_files('cssselect2')
pyphen_datas = collect_data_files('pyphen')

# Application static files
app_datas = [
    ('./frontend', 'frontend'),
    ('./backend/templates', 'templates'),
]

# Combine all data files
all_datas = (
    weasyprint_datas +
    cairocffi_datas +
    tinycss2_datas +
    cssselect2_datas +
    pyphen_datas +
    app_datas
)

# GTK runtime binaries
# IMPORTANT: Update this path to match your GTK3 installation
# Download from: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases
gtk_path = 'C:/GTK3'  # Change this to your GTK installation path

gtk_binaries = []
if os.path.exists(gtk_path):
    # Include GTK DLLs
    gtk_bin = os.path.join(gtk_path, 'bin')
    if os.path.exists(gtk_bin):
        gtk_binaries.append((os.path.join(gtk_bin, '*.dll'), 'gtk3_runtime/bin'))

    # Include GTK lib directory
    gtk_lib = os.path.join(gtk_path, 'lib')
    if os.path.exists(gtk_lib):
        gtk_binaries.append((gtk_lib, 'gtk3_runtime/lib'))

    # Include GTK etc directory (for fonts)
    gtk_etc = os.path.join(gtk_path, 'etc')
    if os.path.exists(gtk_etc):
        gtk_binaries.append((gtk_etc, 'gtk3_runtime/etc'))

    # Include GTK share directory
    gtk_share = os.path.join(gtk_path, 'share')
    if os.path.exists(gtk_share):
        gtk_binaries.append((os.path.join(gtk_share, 'glib-2.0'), 'gtk3_runtime/share/glib-2.0'))
else:
    print("WARNING: GTK path not found at:", gtk_path)
    print("Please download and install GTK3 from:")
    print("https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases")

# Hidden imports that PyInstaller might miss
hidden_imports = [
    # Uvicorn and FastAPI
    'uvicorn.logging',
    'uvicorn.loops',
    'uvicorn.loops.auto',
    'uvicorn.protocols',
    'uvicorn.protocols.http',
    'uvicorn.protocols.http.auto',
    'uvicorn.protocols.websockets',
    'uvicorn.protocols.websockets.auto',
    'uvicorn.lifespan',
    'uvicorn.lifespan.on',
    # WeasyPrint dependencies
    'weasyprint',
    'cairocffi',
    'cairosvg',
    'tinycss2',
    'cssselect2',
    'pyphen',
    'pydyf',
    'brotli',
    'cffi',
    'PIL',
    'PIL._imagingtk',
    'PIL._tkinter_finder',
    # Other
    'requests',
]

a = Analysis(
    ['launcher.py'],
    pathex=[],
    binaries=gtk_binaries,
    datas=all_datas,
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'tkinter',  # Exclude unused GUI libraries
        'matplotlib',
        'numpy',
        'pandas',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='ShiftHandoverApp',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,  # Use UPX compression
    console=True,  # Set to False to hide console window in production
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    # icon='icon.ico',  # Uncomment and add your icon file
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='ShiftHandoverApp',
)
