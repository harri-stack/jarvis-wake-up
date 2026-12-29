# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['wake-up.py'],
    pathex=[],
    binaries=[('C:/Users/harri/AppData/Local/Programs/Python/Python313/Scripts/piper.exe', '.')],
    datas=[('C:/Users/harri/OneDrive/Desktop/wake-up/en_GB-alan-medium.onnx', '.'), ('C:/Users/harri/OneDrive/Desktop/wake-up/en_GB-alan-medium.onnx.json', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='wake-up',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
