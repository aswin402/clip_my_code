# Installation Guide - Code Extract Screenshot

## Quick Installation

### Option 1: Automatic Setup (Recommended)

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
./run.sh
```

The script will:
1. Install required system packages (prompts for sudo password)
2. Create a Python virtual environment with system packages access
3. Install Python dependencies (pytesseract, Pillow, regex)
4. Launch the application

---

## Option 2: Manual Installation (Step by Step)

### Step 1: Install System Dependencies

```bash
sudo apt-get update
sudo apt-get install -y \
    python3-gi \
    python3-venv \
    gir1.2-gtk-4.0 \
    gir1.2-adw-1 \
    gir1.2-gtksource-5 \
    libgirepository-1.0-dev \
    tesseract-ocr \
    gnome-screenshot \
    xclip \
    ffmpeg
```

### Step 2: Create Virtual Environment

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
python3 -m venv --system-site-packages venv
source venv/bin/activate
```

### Step 3: Install Python Packages

```bash
pip install --upgrade pip setuptools wheel
pip install pytesseract Pillow regex
```

### Step 4: Run the Application

```bash
export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
python venv/bin/python src/main.py
```

---

## Option 3: Using Make

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code
make install
make run
```

**Note**: You'll need to have the system dependencies installed first (Step 1 above).

---

## Troubleshooting Installation

### Issue: "sudo: a terminal is required to read the password"

**Solution**: Run the installation steps manually:

1. Install system packages first:
   ```bash
   sudo apt-get update
   sudo apt-get install -y python3-gi python3-venv gir1.2-gtk-4.0 gir1.2-adw-1 gir1.2-gtksource-5 libgirepository-1.0-dev tesseract-ocr gnome-screenshot xclip ffmpeg
   ```

2. Then run the setup script:
   ```bash
   ./run.sh
   ```

### Issue: "ModuleNotFoundError: No module named 'gi'"

**Solution**: Install python3-gi system package:
```bash
sudo apt-get install python3-gi
```

### Issue: "Tesseract not found"

**Solution**: Install tesseract-ocr:
```bash
sudo apt-get install tesseract-ocr
```

### Issue: "Command 'gdk-pixbuf-pixdata' not found"

**Solution**: Install development packages:
```bash
sudo apt-get install libgdk-pixbuf2.0-dev
```

### Issue: Virtual environment creation fails

**Solution**: Ensure python3-venv is installed:
```bash
sudo apt-get install python3-venv python3-full
```

---

## Verifying Installation

After installation, verify everything is working:

```bash
# Check that system packages are installed
python3 -c "import gi; gi.require_version('Gtk', '4.0'); from gi.repository import Gtk; print('GTK4: OK')"
python3 -c "import gi; gi.require_version('Adw', '1'); from gi.repository import Adw; print('Libadwaita: OK')"

# Check Python packages in venv
source venv/bin/activate
python -c "import pytesseract; print('pytesseract: OK')"
python -c "import PIL; print('Pillow: OK')"
python -c "import regex; print('regex: OK')"

# Check Tesseract installation
tesseract --version
```

---

## Minimal Installation (Without OCR)

If you only want to use the UI without OCR functionality:

```bash
sudo apt-get install -y \
    python3-gi \
    python3-venv \
    gir1.2-gtk-4.0 \
    gir1.2-adw-1 \
    gir1.2-gtksource-5 \
    libgirepository-1.0-dev

cd /home/aswin/programming/vscode/projects/clip_my_code
python3 -m venv --system-site-packages venv
source venv/bin/activate
pip install Pillow regex
```

---

## OS-Specific Instructions

### Ubuntu 24.04 (Noble Numbat)
```bash
sudo apt-get update
sudo apt-get install -y \
    python3 python3-gi python3-venv python3-full \
    libgtk-4-dev gir1.2-gtk-4.0 \
    libadwaita-1-dev gir1.2-adw-1 \
    libgtksourceview-5-dev gir1.2-gtksource-5 \
    libgirepository1.0-dev libgirepository-1.0-1 \
    tesseract-ocr libtesseract-dev \
    gnome-screenshot xclip ffmpeg
```

### Ubuntu 22.04 (Jammy Jellyfish)
```bash
sudo apt-get update
sudo apt-get install -y \
    python3 python3-gi python3-venv \
    libgtk-4-dev gir1.2-gtk-4.0 \
    libadwaita-1-dev gir1.2-adw-1 \
    libgtksourceview-5-dev gir1.2-gtksource-5 \
    libgirepository1.0-dev \
    tesseract-ocr libtesseract-dev \
    gnome-screenshot xclip ffmpeg
```

### Debian 12 (Bookworm)
```bash
sudo apt-get update
sudo apt-get install -y \
    python3 python3-gi python3-venv python3-full \
    libgtk-4-dev gir1.2-gtk-4.0 \
    libadwaita-1-dev gir1.2-adw-1 \
    libgtksourceview-5-dev gir1.2-gtksource-5 \
    libgirepository1.0-dev \
    tesseract-ocr libtesseract-dev \
    gnome-screenshot xclip ffmpeg
```

### Fedora 40+
```bash
sudo dnf install -y \
    python3-devel \
    gobject-introspection-devel \
    gtk4-devel \
    libadwaita-devel \
    gtksourceview5-devel \
    libgirepository-devel \
    tesseract tesseract-devel \
    gnome-screenshot xclip ffmpeg
```

### Arch Linux
```bash
sudo pacman -S \
    python \
    python-gobject \
    gtk4 \
    libadwaita \
    gtksourceview5 \
    gobject-introspection \
    tesseract \
    gnome-screenshot \
    xclip \
    ffmpeg
```

---

## Next Steps

After successful installation:

1. Launch the application:
   ```bash
   ./run.sh
   ```

2. Or activate the venv and run directly:
   ```bash
   source venv/bin/activate
   export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
   python src/main.py
   ```

3. Read the [README.md](README.md) for full feature documentation

4. Check [QUICK_REFERENCE.txt](QUICK_REFERENCE.txt) for quick commands

---

## Uninstallation

To remove the application:

```bash
cd /home/aswin/programming/vscode/projects/clip_my_code

# Remove virtual environment
rm -rf venv

# Remove cached Python files
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# To remove system packages (optional):
# sudo apt-get remove python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 gir1.2-gtksource-5 libgirepository-1.0-dev tesseract-ocr
```

---

## Getting Help

If you encounter issues:

1. Check the [QUICK_REFERENCE.txt](QUICK_REFERENCE.txt) troubleshooting section
2. Review the [README.md](README.md) documentation
3. Look at error messages carefully - they often indicate what's missing
4. See the troubleshooting section above

---

**Installation Guide Complete!**

You're ready to extract code from screenshots with OCR. Enjoy! 🚀
