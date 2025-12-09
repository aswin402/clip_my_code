#!/bin/bash

set -e

echo "Code Extract Screenshot - Dependency Installer"
echo "=============================================="
echo ""

if [ "$EUID" -ne 0 ]; then
    echo "This script must be run with sudo for system package installation."
    echo ""
    echo "Run with: sudo ./install-deps.sh"
    exit 1
fi

echo "Installing system dependencies..."
echo ""

apt-get update

apt-get install -y \
    python3 \
    python3-gi \
    python3-pip \
    python3-venv \
    python3-full \
    libgtk-4-dev \
    gir1.2-gtk-4.0 \
    libadwaita-1-dev \
    gir1.2-adw-1 \
    libgtksourceview-5-dev \
    gir1.2-gtksource-5 \
    libgirepository-1.0-dev \
    libgirepository1.0 \
    tesseract-ocr \
    libtesseract-dev \
    gnome-screenshot \
    xclip \
    ffmpeg

echo ""
echo "✓ System dependencies installed successfully!"
echo ""
echo "Next steps:"
echo "1. Run: ./run.sh"
echo "   Or"
echo "2. Run: make install && make run"
echo ""
