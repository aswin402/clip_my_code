# Getting Started with Code Extract Screenshot

## Quick Start (Recommended)

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
chmod +x run.sh
./run.sh
```

The script will:
1. Install Python dependencies
2. Install system packages (uses `apt-get`)
3. Launch the application

## Alternative: Using Make

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
make install
make run
```

## Alternative: Manual Installation

### 1. Install System Dependencies

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install -y \
    python3-gi \
    python3-pip \
    gir1.2-gtk-4.0 \
    gir1.2-adw-1 \
    gir1.2-gtksource-5 \
    tesseract-ocr \
    gnome-screenshot \
    xclip \
    ffmpeg
```

**Fedora/RHEL:**
```bash
sudo dnf install -y \
    python3-gobject \
    python3-pip \
    gtk4-devel \
    libadwaita-devel \
    gtksourceview5-devel \
    tesseract \
    gnome-screenshot \
    xclip \
    ffmpeg
```

**Arch Linux:**
```bash
sudo pacman -S \
    python \
    python-pip \
    gtk4 \
    libadwaita \
    gtksourceview5 \
    tesseract \
    gnome-screenshot \
    xclip \
    ffmpeg
```

### 2. Install Python Dependencies

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
pip3 install -r requirements.txt
```

### 3. Run the Application

```bash
export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
python3 src/main.py
```

## Development Setup

If you want to modify and develop:

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
make install-dev

# Run with debug output
make run-dev

# Format code
make format

# Check code quality
make lint
```

## Verifying Installation

Check that all dependencies are installed:

```bash
make deps-check
```

This will verify:
- ✓ tesseract-ocr
- ✓ gnome-screenshot
- ✓ xclip
- ✓ ffmpeg
- ✓ GTK4
- ✓ Libadwaita
- ✓ GtkSourceView5

## Troubleshooting

### ImportError: gi not found
```bash
sudo apt-get install python3-gi
```

### ImportError: pytesseract not found
```bash
pip3 install pytesseract
```

### Tesseract not found
```bash
sudo apt-get install tesseract-ocr
# Verify:
tesseract --version
```

### GTK4/Libadwaita version mismatch
```bash
# Check versions
python3 -c "import gi; gi.require_version('Gtk', '4.0'); from gi.repository import Gtk; print(Gtk.MAJOR_VERSION)"
python3 -c "import gi; gi.require_version('Adw', '1'); from gi.repository import Adw; print(Adw.MAJOR_VERSION)"

# Should be: Gtk 4.x, Adw 1.x
```

### Screenshot fails
Ensure at least one backend is available:
```bash
which gnome-screenshot    # Preferred
which ffmpeg              # Fallback
```

### No output window appears
Check D-Bus session:
```bash
echo $DBUS_SESSION_BUS_ADDRESS
# Should output something like: unix:path=/run/user/1000/bus
```

If empty, restart your session or:
```bash
eval $(dbus-launch --sh-syntax)
export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
python3 src/main.py
```

## File Structure Reference

```
clip_my_code/
├── src/
│   ├── main.py                    # Application entry
│   ├── ui/
│   │   ├── main_window.py         # Main window
│   │   ├── screenshot_page.py     # Capture UI
│   │   ├── options_panel.py       # Settings
│   │   ├── bottom_bar.py          # Action buttons
│   │   └── result_window.py       # Code viewer
│   └── services/
│       ├── screenshot.py          # Screenshot capture
│       ├── ocr.py                # OCR extraction
│       ├── code_cleaner.py       # Text cleaning
│       ├── language_detector.py  # Language detection
│       ├── formatter.py          # Code formatting
│       └── clipboard.py          # Clipboard ops
├── assets/
│   └── icons/app-icon.svg
├── data/
│   ├── org.gnome.CodeExtract.desktop
│   ├── org.gnome.CodeExtract.service
│   └── org.gnome.CodeExtract.metainfo.xml
├── flatpak/
│   └── org.gnome.CodeExtract.yml
├── run.sh                        # Quick start script
├── setup.py                      # Package installer
├── Makefile                      # Build automation
├── requirements.txt              # Python deps
├── README.md                     # Full documentation
└── GETTING_STARTED.md           # This file
```

## System Integration

After installation, you can add the application to your system:

### GNOME Application Menu
```bash
mkdir -p ~/.local/share/applications/
cp data/org.gnome.CodeExtract.desktop ~/.local/share/applications/
update-desktop-database ~/.local/share/applications/
```

### System-wide Installation
```bash
sudo make install-sys
```

## Next Steps

1. **Read the README.md** for full feature documentation
2. **Configure formatters** for your programming languages (optional)
3. **Take a screenshot** and extract code!
4. **Report issues** on GitHub

## Getting Help

- Check the README.md for detailed documentation
- Look at example usage in the code
- Check the Makefile for available commands
- Review error messages carefully

## Uninstalling

```bash
# User-local removal
pip3 uninstall code-extract-screenshot

# System-wide removal
sudo pip3 uninstall code-extract-screenshot

# Remove desktop entry
rm ~/.local/share/applications/org.gnome.CodeExtract.desktop
```

Enjoy extracting code from screenshots! 🚀
