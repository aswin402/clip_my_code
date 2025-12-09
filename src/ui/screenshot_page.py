import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw, GLib
from .options_panel import OptionsPanel
from .bottom_bar import BottomBar
from services.screenshot import ScreenshotService
from services.ocr import OCRService
from services.code_cleaner import CodeCleaner
from services.language_detector import LanguageDetector
from services.formatter import CodeFormatter
from .result_window import ResultWindow


class ScreenshotPage(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        self.set_margin_top(24)
        self.set_margin_bottom(24)
        self.set_margin_start(24)
        self.set_margin_end(24)
        self.set_homogeneous(False)
        
        self.screenshot_service = ScreenshotService()
        self.ocr_service = OCRService()
        self.code_cleaner = CodeCleaner()
        self.language_detector = LanguageDetector()
        self.code_formatter = CodeFormatter()
        
        self.options_panel = OptionsPanel()
        self.bottom_bar = BottomBar()
        
        self._setup_header()
        self._setup_buttons()
        
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_child(self.options_panel)
        scrolled.set_vexpand(True)
        scrolled.set_hexpand(True)
        
        self.append(scrolled)
        self.append(self.bottom_bar)
        
        self.bottom_bar.connect_capture_handler(self._on_capture_clicked)

    def _setup_header(self):
        header = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        
        title = Gtk.Label()
        title.set_markup("<span size='large' weight='bold'>Take Screenshot</span>")
        title.set_halign(Gtk.Align.CENTER)
        
        subtitle = Gtk.Label()
        subtitle.set_text("Capture code and extract it with OCR")
        subtitle.set_css_classes(['subtitle'])
        subtitle.set_halign(Gtk.Align.CENTER)
        
        header.append(title)
        header.append(subtitle)
        
        self.insert_child_after(header, None)

    def _setup_buttons(self):
        button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        button_box.set_halign(Gtk.Align.CENTER)
        button_box.set_homogeneous(False)
        
        capture_area_btn = Gtk.Button(label="Capture Area")
        capture_area_btn.set_css_classes(['suggested-action', 'pill'])
        capture_area_btn.connect('clicked', self._on_capture_area)
        
        capture_window_btn = Gtk.Button(label="Capture Window")
        capture_window_btn.set_css_classes(['suggested-action', 'pill'])
        capture_window_btn.connect('clicked', self._on_capture_window)
        
        capture_fullscreen_btn = Gtk.Button(label="Capture Fullscreen")
        capture_fullscreen_btn.set_css_classes(['suggested-action', 'pill'])
        capture_fullscreen_btn.connect('clicked', self._on_capture_fullscreen)
        
        button_box.append(capture_area_btn)
        button_box.append(capture_window_btn)
        button_box.append(capture_fullscreen_btn)
        
        self.insert_child_after(button_box, None)

    def _on_capture_clicked(self):
        pass

    def _on_capture_area(self, button):
        GLib.idle_add(self._capture_and_process, 'area')

    def _on_capture_window(self, button):
        GLib.idle_add(self._capture_and_process, 'window')

    def _on_capture_fullscreen(self, button):
        GLib.idle_add(self._capture_and_process, 'fullscreen')

    def _capture_and_process(self, capture_type):
        delay = self.options_panel.get_delay()
        if delay > 0:
            GLib.timeout_add_seconds(delay, self._do_capture, capture_type)
        else:
            self._do_capture(capture_type)
        return False

    def _do_capture(self, capture_type):
        try:
            screenshot_path = self.screenshot_service.capture(capture_type)
            
            if not screenshot_path:
                self._show_error("Failed to capture screenshot")
                return False
            
            code_text = self.ocr_service.extract_text(screenshot_path)
            
            if not code_text:
                self._show_error("No text detected in screenshot")
                return False
            
            cleaned_code = self.code_cleaner.clean(code_text)
            language = self.language_detector.detect(cleaned_code)
            formatted_code = self.code_formatter.format(cleaned_code, language)
            
            if self.options_panel.get_auto_copy():
                from services.clipboard import ClipboardManager
                ClipboardManager.copy(formatted_code)
            
            result_window = ResultWindow(
                code=formatted_code,
                language=language,
                screenshot_path=screenshot_path
            )
            result_window.present()
            
            if self.options_panel.get_auto_save_screenshot():
                import shutil
                from pathlib import Path
                home = Path.home()
                screenshots_dir = home / 'Pictures' / 'CodeExtract'
                screenshots_dir.mkdir(parents=True, exist_ok=True)
                
                from datetime import datetime
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                dest_path = screenshots_dir / f'code_{timestamp}.png'
                shutil.copy2(screenshot_path, dest_path)
        
        except Exception as e:
            self._show_error(f"Error: {str(e)}")
        
        return False

    def _show_error(self, message):
        dialog = Gtk.AlertDialog()
        dialog.set_message(message)
        dialog.set_detail("Please try again.")
        dialog.present(self.get_root())
