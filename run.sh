#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

VENV_DIR="$SCRIPT_DIR/venv"

echo "Code Extract Screenshot - Setup & Run"
echo "===================================="
echo ""

echo "Checking system dependencies..."

if command -v apt-get &> /dev/null; then
    echo "Verifying required system packages..."
    
    PACKAGES="python3-gi python3-venv gir1.2-gtk-4.0 gir1.2-adw-1 gir1.2-gtksource-5 libgirepository-1.0-dev tesseract-ocr gnome-screenshot xclip"
    
    echo "This script needs to install system packages. You may be prompted for your password."
    echo ""
    
    sudo apt-get update >/dev/null 2>&1
    sudo apt-get install -y $PACKAGES >/dev/null 2>&1 || \
    sudo apt-get install -y $PACKAGES
    
    echo "✓ System packages installed"
else
    echo "⚠️  apt-get not found. Please install required system packages manually:"
    echo "   python3-gi python3-venv gir1.2-gtk-4.0 gir1.2-adw-1"
    echo "   gir1.2-gtksource-5 libgirepository-1.0-dev tesseract-ocr"
    echo "   gnome-screenshot xclip"
fi

echo ""
echo "Setting up Python virtual environment..."

if [ ! -d "$VENV_DIR" ]; then
    # Clear snap environment during venv creation to avoid snap library conflicts
    (
        unset SNAP SNAP_REVISION SNAP_REAL_HOME SNAP_USER_COMMON SNAP_EUID SNAP_CONTEXT
        unset SNAP_ARCH SNAP_INSTANCE_NAME SNAP_USER_DATA SNAP_LAUNCHER_ARCH_TRIPLET SNAP_UID SNAP_NAME
        python3 -m venv --system-site-packages "$VENV_DIR"
    )
    echo "✓ Virtual environment created"
else
    echo "✓ Using existing virtual environment"
fi

# Clear snap environment before activating venv
unset SNAP SNAP_REVISION SNAP_REAL_HOME SNAP_USER_COMMON SNAP_EUID SNAP_CONTEXT
unset SNAP_ARCH SNAP_INSTANCE_NAME SNAP_USER_DATA SNAP_LAUNCHER_ARCH_TRIPLET SNAP_UID SNAP_NAME
unset LD_LIBRARY_PATH

source "$VENV_DIR/bin/activate"

echo "Installing Python packages..."

pip install --upgrade pip setuptools wheel >/dev/null 2>&1
pip install pytesseract Pillow regex >/dev/null 2>&1

echo "✓ Python packages installed"
echo ""
echo "Launching Code Extract Screenshot..."
echo ""

export PYTHONPATH="$SCRIPT_DIR/src:$PYTHONPATH"

# Preload system libc and libpthread to avoid snap conflicts
export LD_PRELOAD="/usr/lib/x86_64-linux-gnu/libpthread.so.0:/usr/lib/x86_64-linux-gnu/libc.so.6"

python "$SCRIPT_DIR/src/main.py"
