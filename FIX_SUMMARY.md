# Installation Fix - PEP 668 Compliance

## Problem

When running `./run.sh`, you received:

```
error: externally-managed-environment
× This environment is externally managed
```

This is due to **PEP 668** - a Python Enhancement Proposal that prevents pip from installing packages system-wide in Debian/Ubuntu systems to avoid breaking the system Python installation.

## Solution Implemented

The project has been updated to use a **virtual environment with system-site-packages access**, which is the recommended approach for GTK applications that require system libraries.

### Changes Made

#### 1. **run.sh** - Complete rewrite
- ✅ Creates Python virtual environment with `--system-site-packages` flag
- ✅ Installs system packages via apt first (not pip)
- ✅ Installs only pure-Python packages in venv (pytesseract, Pillow, regex)
- ✅ System GTK libraries (python3-gi, gir1.2-*) installed via apt
- ✅ Handles sudo password prompts gracefully

#### 2. **requirements.txt** - Simplified
- ❌ Removed: `PyGObject>=3.46.0` (install via apt instead)
- ✅ Kept: `pytesseract`, `Pillow`, `regex` (pure Python packages)

#### 3. **New Files Added**
- **INSTALL.md** - Comprehensive installation guide with OS-specific instructions
- **install-deps.sh** - Standalone script to install system dependencies as root

#### 4. **Makefile** - Updated for venv usage
- Uses venv Python and pip paths
- Automatic venv creation with `make venv`
- All targets use venv Python

---

## How to Install Now

### Method 1: Automatic (Easiest)

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
./run.sh
```

The script:
1. Checks for system packages
2. Installs missing system packages via sudo
3. Creates Python virtual environment
4. Installs Python packages
5. Launches the application

### Method 2: Pre-install Dependencies

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
sudo ./install-deps.sh
./run.sh
```

This separates dependency installation from app launching.

### Method 3: Manual Steps

```bash
# Install system dependencies
sudo apt-get update
sudo apt-get install -y \
    python3 python3-gi python3-venv python3-full \
    gir1.2-gtk-4.0 gir1.2-adw-1 gir1.2-gtksource-5 \
    libgirepository-1.0-dev tesseract-ocr gnome-screenshot xclip ffmpeg

# Create venv
cd /home/aswin/programming/vscode/projects/clip_my_code
python3 -m venv --system-site-packages venv
source venv/bin/activate

# Install Python packages
pip install pytesseract Pillow regex

# Run app
export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
python src/main.py
```

---

## Understanding the Fix

### Why Virtual Environment with System-Site-Packages?

```
┌─────────────────────────────────┐
│  System Python (Protected)      │
│  - python3-gi                   │  ← System packages
│  - gir1.2-gtk-4.0               │     (apt installed)
│  - gir1.2-adw-1             │
│  - (cannot modify with pip)     │
└─────────────────────────────────┘
           ↑
           │ accessed via
           │
┌─────────────────────────────────┐
│  Virtual Environment            │
│  - pytesseract                  │  ← Pure Python packages
│  - Pillow                       │     (venv/bin/pip)
│  - regex                        │     (PEP 668 compliant)
│  - (isolated installation)      │
└─────────────────────────────────┘
```

### Benefits

1. **PEP 668 Compliant** - Respects system integrity
2. **No --break-system-packages Needed** - Safer approach
3. **Isolated Dependencies** - Python packages don't affect system
4. **Access to System Libraries** - Can use GTK libraries
5. **Easy Cleanup** - Just delete `venv/` directory

---

## Verification

After installation, verify everything works:

```bash
# Activate venv
source venv/bin/activate

# Test imports
python -c "import gi; gi.require_version('Gtk', '4.0'); print('✓ GTK4')"
python -c "import gi; gi.require_version('Adw', '1'); print('✓ Libadwaita')"
python -c "import pytesseract; print('✓ pytesseract')"
python -c "import PIL; print('✓ Pillow')"

# Test Tesseract
tesseract --version
```

---

## Troubleshooting

### Still getting PEP 668 error?

1. Ensure virtual environment uses `--system-site-packages`:
   ```bash
   python3 -m venv --system-site-packages venv
   ```

2. Make sure you're using venv Python:
   ```bash
   source venv/bin/activate
   which python  # Should show venv/bin/python
   ```

### ModuleNotFoundError: No module named 'gi'

This means the venv isn't accessing system packages. Recreate it:

```bash
rm -rf venv
python3 -m venv --system-site-packages venv
source venv/bin/activate
pip install pytesseract Pillow regex
```

### Tesseract not found

Install it via apt:
```bash
sudo apt-get install tesseract-ocr
```

### Still having issues?

See **INSTALL.md** for comprehensive troubleshooting and OS-specific instructions.

---

## Key Files Changed/Added

| File | Change | Reason |
|------|--------|--------|
| run.sh | Complete rewrite | Use venv with system packages |
| requirements.txt | Removed PyGObject | Install via apt instead |
| INSTALL.md | **New** | Comprehensive installation guide |
| install-deps.sh | **New** | Standalone dependency installer |
| Makefile | Updated | Use venv Python/pip |
| .gitignore | Updated | Ignore venv directory |

---

## Technical Background

**PEP 668** (Flexible distribution Python installation) was introduced to prevent accidentally breaking system Python installations by installing incompatible packages.

**Our Approach:**
- Use system-managed packages for GTK (via apt)
- Use venv for application-specific pure Python packages
- This is the recommended approach for GTK applications

**Why not use --break-system-packages?**
- Not recommended by Python community
- Could break system package manager
- Our solution is cleaner and more maintainable

---

## Future Updates

If you update the application:

1. System packages (GTK, etc.) update automatically with system updates
2. Python packages update with:
   ```bash
   source venv/bin/activate
   pip install --upgrade -r requirements.txt
   ```

3. No need to worry about PEP 668 compliance - our setup is compliant!

---

## Summary

✅ **The application now follows Python best practices**
✅ **PEP 668 compliant**
✅ **Virtual environment isolated**
✅ **System integrity protected**
✅ **Easy to install and maintain**

You can now run `./run.sh` without PEP 668 errors! 🎉
