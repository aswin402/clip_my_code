# Snap Environment Libpthread Issue & Solution

## Problem (Now Fixed ✅)

Previously, when running from **VS Code (snap version)**, the application would crash with:

```
python: symbol lookup error: /snap/core20/current/lib/x86_64-linux-gnu/libpthread.so.0: 
undefined symbol: __libc_pthread_init, version GLIBC_PRIVATE
```

## Root Cause

- VS Code is installed as a snap package on your system
- Snap's namespace isolation causes library conflicts when running Python
- The snap environment tries to use libpthread from snap/core20 instead of the system version
- This creates a GLIBC version mismatch that crashed the application

## ✅ Solution (AUTOMATIC - No Action Needed)

The application now **automatically handles this issue** by preloading the correct system libraries:

```bash
export LD_PRELOAD="/usr/lib/x86_64-linux-gnu/libpthread.so.0:/usr/lib/x86_64-linux-gnu/libc.so.6"
```

Both `run.sh` and `run-outside-snap.sh` include this fix automatically.

## How to Run the App

### Option 1: Use `./run.sh` (Recommended)

```bash
cd /path/to/clip_my_code
./run.sh
```

This is the main launcher that:
- Checks and installs system dependencies
- Creates Python virtual environment
- Sets up correct library preloading
- Launches the application

### Option 2: Use `./run-outside-snap.sh` (Faster alternative)

```bash
cd /path/to/clip_my_code
./run-outside-snap.sh
```

Simpler script that skips dependency checks if already installed.

### Option 3: Manual Command (For debugging)

```bash
cd /path/to/clip_my_code
source venv/bin/activate
export PYTHONPATH="$PWD/src:$PYTHONPATH"
export LD_PRELOAD="/usr/lib/x86_64-linux-gnu/libpthread.so.0:/usr/lib/x86_64-linux-gnu/libc.so.6"
python src/main.py
```

## Technical Details

The fix works by preloading the system versions of critical libraries:

1. **libpthread.so.0** - Pthread library from system, not snap
2. **libc.so.6** - C standard library from system, not snap

This forces Python to use the correct system libraries instead of the snap-confined versions that have incompatible GLIBC symbols.

## Verification

The application is successfully running if:
- The GUI window appears
- No "ModuleNotFoundError" or "Traceback" messages appear
- The GTK warnings about CSS theme properties can be ignored (they're harmless)

```
(main.py:XXX): Gtk-WARNING **: Theme parser error: gtk.css:XXXX:X-X: No property named "--accent-bg-color"
```

These warnings are normal and don't affect functionality.

## If You Still Have Issues

1. **Ensure venv exists**: `ls -la venv/`
2. **Check packages**: `venv/bin/pip list | grep -E "pytesseract|Pillow|regex"`
3. **Refresh venv** (if needed):
   ```bash
   rm -rf venv
   python3 -m venv --system-site-packages venv
   ./run.sh
   ```
4. **Try from a non-snap terminal** if available (system terminal, GNOME Terminal via apt)

## Why This Works

The snap namespace isolation interferes with library loading at the system level. By explicitly preloading the system libraries before Python starts, we ensure it uses the correct versions and avoid the GLIBC version mismatch that was causing the crash.
