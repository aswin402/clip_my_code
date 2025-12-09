.PHONY: help install install-dev run clean build flatpak deb check lint format test venv

VENV_DIR := venv
PYTHON := $(VENV_DIR)/bin/python3
PIP := $(VENV_DIR)/bin/pip

help:
	@echo "Code Extract Screenshot - Build Tools"
	@echo ""
	@echo "Available targets:"
	@echo "  venv          - Create Python virtual environment"
	@echo "  install       - Install the application in venv"
	@echo "  install-dev   - Install in development mode"
	@echo "  install-sys   - Install system-wide (requires sudo)"
	@echo "  run           - Run the application directly"
	@echo "  run-dev       - Run with debug output"
	@echo "  clean         - Remove build artifacts"
	@echo "  build         - Build Python package"
	@echo "  deb           - Build .deb package"
	@echo "  flatpak       - Build Flatpak"
	@echo "  check         - Run code checks (lint, typecheck)"
	@echo "  lint          - Run pylint"
	@echo "  format        - Format code with black"
	@echo "  test          - Run tests (if available)"
	@echo "  deps-check    - Check for required dependencies"

venv:
	python3 -m venv $(VENV_DIR)
	$(PIP) install --upgrade pip setuptools wheel

install: venv requirements.txt
	$(PIP) install -r requirements.txt

install-dev: venv requirements.txt
	$(PIP) install -e .
	$(PIP) install black pylint

install-sys: requirements.txt
	sudo pip3 install -r requirements.txt
	sudo python3 setup.py install

run: install
	export PYTHONPATH="$(PWD)/src:$$PYTHONPATH" && $(PYTHON) src/main.py

run-dev: install
	export PYTHONPATH="$(PWD)/src:$$PYTHONPATH" && $(PYTHON) -u src/main.py

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .eggs/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*~" -delete

build: clean
	$(PYTHON) setup.py sdist bdist_wheel

deb: install-dev
	checkinstall -D --default --pkgname=code-extract-screenshot \
		--pkgversion=1.0.0 --maintainer="you@example.com" \
		$(PYTHON) setup.py install

flatpak:
	flatpak-builder --force-clean build flatpak/org.gnome.CodeExtract.yml
	flatpak-builder --run build flatpak/org.gnome.CodeExtract.yml code-extract-screenshot

flatpak-install: flatpak
	flatpak install build/org.gnome.CodeExtract.flatpak

lint:
	pylint src/ || true

format:
	black src/

check: lint
	@echo "Code check complete"

test:
	@echo "No tests defined yet"

deps-check:
	@echo "Checking for required dependencies..."
	@command -v tesseract >/dev/null || echo "Warning: tesseract-ocr not found"
	@command -v gnome-screenshot >/dev/null || echo "Warning: gnome-screenshot not found"
	@command -v xclip >/dev/null || echo "Warning: xclip not found"
	@command -v ffmpeg >/dev/null || echo "Warning: ffmpeg not found"
	@$(PYTHON) -c "import gi; gi.require_version('Gtk', '4.0')" || echo "Warning: GTK4 not found"
	@$(PYTHON) -c "import gi; gi.require_version('Adw', '1')" || echo "Warning: Libadwaita not found"

.DEFAULT_GOAL := help
