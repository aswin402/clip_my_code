#!/bin/bash

# This script is a convenient alternative to ./run.sh
# It clears snap environment variables to avoid libpthread conflicts
# when running from VS Code snap environment

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

VENV_DIR="$SCRIPT_DIR/venv"

if [ ! -d "$VENV_DIR" ]; then
    echo "Creating Python virtual environment..."
    (
        unset SNAP SNAP_REVISION SNAP_REAL_HOME SNAP_USER_COMMON SNAP_EUID SNAP_CONTEXT
        unset SNAP_ARCH SNAP_INSTANCE_NAME SNAP_USER_DATA SNAP_LAUNCHER_ARCH_TRIPLET SNAP_UID SNAP_NAME
        python3 -m venv --system-site-packages "$VENV_DIR"
    )
fi

echo "Starting Code Extract Screenshot..."
echo ""

# Clear snap environment to avoid libpthread conflicts
unset SNAP SNAP_REVISION SNAP_REAL_HOME SNAP_USER_COMMON SNAP_EUID SNAP_CONTEXT
unset SNAP_ARCH SNAP_INSTANCE_NAME SNAP_USER_DATA SNAP_LAUNCHER_ARCH_TRIPLET SNAP_UID SNAP_NAME
unset LD_LIBRARY_PATH

source "$VENV_DIR/bin/activate"

# Ensure packages are installed
pip install -q --upgrade pip setuptools wheel 2>/dev/null || true
pip install -q pytesseract Pillow regex 2>/dev/null || true

export PYTHONPATH="$SCRIPT_DIR/src:$PYTHONPATH"

# Preload system libc and libpthread to avoid snap conflicts
export LD_PRELOAD="/usr/lib/x86_64-linux-gnu/libpthread.so.0:/usr/lib/x86_64-linux-gnu/libc.so.6"

python "$SCRIPT_DIR/src/main.py"
