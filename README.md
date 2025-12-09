# Code Extract Screenshot

A native GNOME desktop application that captures screenshots and automatically extracts code using OCR. Built with Python, GTK4, and Libadwaita for a modern, native GNOME 45+ experience.

## Features

- 📸 **Screenshot Capture**: Capture area, window, or fullscreen
- 🤖 **Automatic OCR**: Extract text from images using Tesseract
- 🔍 **Language Detection**: Automatically detect programming language
- 🎨 **Code Formatting**: Format code based on detected language
- ✨ **Syntax Highlighting**: View code with GtkSourceView syntax highlighting
- 📋 **Clipboard**: One-click copy to clipboard
- 💾 **Save to File**: Save extracted code with proper file extensions
- 🌙 **Dark/Light Mode**: Full support for system theme switching
- ⚡ **Fast & Responsive**: Lightweight, single-process application
- 🎯 **GNOME Native**: Perfect integration with GNOME 45+ using Libadwaita

## Technology Stack

- **Language**: Python 3.8+
- **UI Framework**: GTK4 + Libadwaita
- **OCR Engine**: Tesseract
- **Code Highlighting**: GtkSourceView5
- **Screenshot Backends**: GNOME Portal, gnome-screenshot, FFmpeg

## Installation

### Prerequisites

- Python 3.8 or higher
- GNOME 45+ (with GTK4 and Libadwaita)
- Tesseract OCR engine
- System libraries: x11-grab capable system

### Quick Start

```bash
# Clone or download the repository
cd code-extract-screenshot

# Make the run script executable
chmod +x run.sh

# Run the application (installs dependencies)
./run.sh
```

### Manual Installation

1. **Install system dependencies** (Ubuntu/Debian):
```bash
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

2. **Install Python dependencies**:
```bash
pip3 install -r requirements.txt
```

3. **Run the application**:
```bash
export PYTHONPATH="$(pwd)/src:$PYTHONPATH"
python3 src/main.py
```

### System-wide Installation

```bash
# Using pip
sudo pip3 install -e .

# Or using setup.py
sudo python3 setup.py install

# Launch from applications menu
code-extract-screenshot
```

## Usage

1. **Launch the Application**: Open from Applications menu or run `code-extract-screenshot`

2. **Take a Screenshot**:
   - Click **Capture Area** to select a region (recommended for code)
   - Click **Capture Window** to capture active window
   - Click **Capture Fullscreen** for entire screen

3. **Configure Options** (optional):
   - **Auto Extract Code**: Automatically detect and extract
   - **Auto Copy to Clipboard**: Copy extracted code automatically
   - **Save Screenshot Automatically**: Save screenshots to `~/Pictures/CodeExtract/`
   - **Capture Delay**: Wait 0, 3, 5, or 10 seconds before capturing

4. **Extract & View Code**:
   - OCR extracts text from the image
   - Language is automatically detected
   - Code is formatted based on language
   - Result window shows syntax-highlighted code

5. **Save or Copy**:
   - **Copy to Clipboard**: Copy formatted code to clipboard
   - **Save to File**: Save code with appropriate file extension
   - **Reformat**: Re-format code using language-specific formatters
   - **Close**: Close the result window

## Supported Languages

The application can detect and format code in:

- Python, JavaScript, TypeScript
- Java, C, C++, Rust, Go
- Ruby, PHP, Swift, Kotlin, Dart
- Bash/Shell, HTML, CSS
- JSON, XML, YAML, SQL

## Configuration

### Environment Variables

```bash
# Enable debug logging
export G_MESSAGES_DEBUG=all

# Set tessdata directory (if not default)
export TESSDATA_PREFIX=/path/to/tessdata

# Force specific display
export DISPLAY=:0
```

### Optional Formatters

For best formatting results, install language-specific formatters:

```bash
# Python
pip3 install black

# JavaScript/TypeScript
npm install -g prettier

# C/C++
sudo apt-get install clang-format

# Rust
rustup component add rustfmt

# Go
go install github.com/golangci/golangci-lint/cmd/golangci-lint@latest

# Dart
sudo apt-get install dart

# Bash
sudo apt-get install shfmt
```

## Project Structure

```
code-extract-screenshot/
├── src/
│   ├── main.py                 # Application entry point
│   ├── ui/
│   │   ├── main_window.py      # Main application window
│   │   ├── screenshot_page.py  # Screenshot capture UI
│   │   ├── options_panel.py    # Settings panel
│   │   ├── bottom_bar.py       # Action buttons
│   │   └── result_window.py    # Code viewer window
│   └── services/
│       ├── screenshot.py       # Screenshot capture backends
│       ├── ocr.py             # Tesseract OCR integration
│       ├── code_cleaner.py    # Text cleaning & normalization
│       ├── language_detector.py # Programming language detection
│       ├── formatter.py       # Code formatting service
│       └── clipboard.py       # Clipboard operations
├── assets/
│   └── icons/
│       └── app-icon.svg       # Application icon
├── data/
│   ├── org.gnome.CodeExtract.desktop
│   ├── org.gnome.CodeExtract.service
│   └── org.gnome.CodeExtract.metainfo.xml
├── flatpak/
│   └── org.gnome.CodeExtract.yml   # Flatpak manifest
├── requirements.txt            # Python dependencies
├── setup.py                   # Package setup
├── run.sh                     # Quick start script
└── README.md                  # This file
```

## Build as Flatpak

```bash
# Install flatpak-builder
sudo apt-get install flatpak-builder

# Build the Flatpak
flatpak-builder --force-clean build flatpak/org.gnome.CodeExtract.yml

# Install
flatpak install build/org.gnome.CodeExtract.flatpak

# Run
flatpak run org.gnome.CodeExtract
```

## Build as .deb Package

```bash
# Using checkinstall
sudo apt-get install checkinstall
sudo checkinstall -D --default --pkgname=code-extract-screenshot python3 setup.py install

# Or build from source
sudo python3 setup.py install --user
```

## Troubleshooting

### Tesseract not found
```bash
sudo apt-get install tesseract-ocr libtesseract-dev
```

### Screenshot fails
Ensure at least one screenshot backend is available:
- `gnome-screenshot` (preferred)
- `ffmpeg` (fallback)
- GNOME Portal (automatic)

### Poor OCR results
- Ensure good contrast and clarity in screenshot
- Use "Capture Area" instead of fullscreen for better focus
- Consider preprocessing the image with an image editor

### Clipboard not working
- Ensure `xclip` is installed: `sudo apt-get install xclip`
- Check that you have D-Bus/X11 access

### Performance issues
- Close other applications
- Reduce screenshot size/resolution
- Disable auto-copy if not needed

### Libpthread symbol lookup error (VS Code snap)

If running from VS Code snap and you see:
```
symbol lookup error: /snap/core20/current/lib/x86_64-linux-gnu/libpthread.so.0
```

This is due to snap environment library conflicts. Use the provided script:
```bash
./run-outside-snap.sh
```

See [SNAP_ENVIRONMENT_FIX.md](SNAP_ENVIRONMENT_FIX.md) for detailed information and other workarounds.

## Contributing

Contributions are welcome! Areas for improvement:

- Additional language support in formatter
- Better OCR preprocessing
- More screenshot backends
- Performance optimizations
- UI/UX improvements
- Bug fixes and testing

## License

GPL-3.0 License - See LICENSE file for details

## Acknowledgments

- GNOME Project for GTK, Libadwaita, and design guidelines
- Tesseract team for OCR engine
- GtkSourceView for syntax highlighting
- Python community for excellent libraries

## Support

- **Issues**: Report bugs on GitHub Issues
- **Discussions**: Join GitHub Discussions
- **Donations**: Support development via GitHub Sponsors

## Roadmap

- [ ] Multi-monitor support
- [ ] Regex-based text extraction
- [ ] Custom formatter plugins
- [ ] Diff view for reformatted code
- [ ] Code snippet sharing
- [ ] Translation support for more languages
- [ ] GPU-accelerated OCR
- [ ] Machine learning for better language detection
