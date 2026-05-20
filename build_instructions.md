# Build & Package Instructions (PyInstaller)

This project is a **Tkinter + OpenCV** desktop app. To run on other computers, package it into native binaries:
- Windows: `dist/AI_Traffic_Dashboard.exe`
- macOS: `dist/AI_Traffic_Dashboard.app`

## 0) Prerequisites
### Install Python deps (local)
```bash
pip install -r requirements.txt
```

### Install PyInstaller
```bash
pip install pyinstaller
```

> Note: OpenCV wheels include native binaries; PyInstaller bundling should work out-of-the-box on the OS where you build.

## 1) Bundle lane_images assets
The dashboard does not currently load lane images in code, but the repository expects assets to be available. We will include the full `lane_images/` directory.

## 2) Windows build (cmd / PowerShell)
From repo root `d:/Traffic_Dashboard`:

```bash
pyinstaller --noconfirm --clean ^
  --onefile ^
  --name AI_Traffic_Dashboard ^
  --add-data "lane_images;lane_images" ^
  --hidden-import PIL.Image ^
  AI_Traffic_Dashboard.py
```

**Output:**
- `dist/AI_Traffic_Dashboard.exe`

### Optional: faster startup
If the onefile bundle is slow on first run, remove `--onefile` and build a folder distribution instead.

## 3) macOS build
Build on macOS (recommended) from repo root:

```bash
pyinstaller --noconfirm --clean \
  --name AI_Traffic_Dashboard \
  --windowed \
  --add-data "lane_images:lane_images" \
  --hidden-import PIL.Image \
  AI_Traffic_Dashboard.py
```

**Output:**
- `dist/AI_Traffic_Dashboard.app`

## 4) Test packaged app
### Windows
```bash
dist\AI_Traffic_Dashboard.exe
```

### macOS
```bash
open dist/AI_Traffic_Dashboard.app
```

## 5) What to share with other systems
Share the produced artifacts from:
- `dist/`

## 6) Common issues
- **Camera not found**: the app expects a webcam at index `0`.
- **PyInstaller missing Qt/Tk**: should not happen for Tkinter on standard Python installs.
- **OpenCV bundling**: if it fails, build again after ensuring `opencv-python` is installed.

