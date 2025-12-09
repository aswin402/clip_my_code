import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
gi.require_version('GtkSource', '5')

from gi.repository import Gtk, Adw, GtkSource, Gio, GLib
from services.clipboard import ClipboardManager
import os
from pathlib import Path


class ResultWindow(Adw.ApplicationWindow):
    def __init__(self, code, language, screenshot_path):
        super().__init__()
        
        self.code = code
        self.language = language
        self.screenshot_path = screenshot_path
        
        self.set_title("Extracted Code")
        self.set_default_size(1200, 800)
        self.set_modal(False)
        
        self._setup_ui()

    def _setup_ui(self):
        header_bar = Adw.HeaderBar()
        
        info_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        info_box.set_halign(Gtk.Align.CENTER)
        
        lang_label = Gtk.Label()
        lang_label.set_markup(f"<b>Language:</b> {self.language}")
        info_box.append(lang_label)
        
        header_bar.set_title_widget(info_box)
        
        vbox = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        vbox.append(header_bar)
        
        code_box = self._create_code_editor()
        vbox.append(code_box)
        
        button_bar = self._create_button_bar()
        vbox.append(button_bar)
        
        self.set_content(vbox)

    def _create_code_editor(self):
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        scrolled.set_hexpand(True)
        
        language_manager = GtkSource.LanguageManager()
        language = language_manager.guess_language(None, f"text/{self.language}")
        
        buffer = GtkSource.Buffer(language=language)
        buffer.set_text(self.code)
        
        view = GtkSource.View(buffer=buffer)
        view.set_css_classes(['monospace'])
        view.set_editable(False)
        view.set_show_line_numbers(True)
        view.set_show_right_margin(True)
        view.set_right_margin_position(100)
        view.set_smart_backspace(True)
        view.set_indent_on_tab(True)
        
        scheme_manager = GtkSource.StyleSchemeManager()
        dark_scheme = scheme_manager.get_scheme('Adwaita-dark')
        buffer.set_style_scheme(dark_scheme)
        
        scrolled.set_child(view)
        return scrolled

    def _create_button_bar(self):
        action_bar = Gtk.ActionBar()
        action_bar.set_css_classes(['background'])
        
        button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        button_box.set_homogeneous(False)
        button_box.set_halign(Gtk.Align.END)
        
        copy_button = Gtk.Button(label="Copy to Clipboard")
        copy_button.set_css_classes(['suggested-action'])
        copy_button.connect('clicked', self._on_copy)
        
        save_button = Gtk.Button(label="Save to File")
        save_button.set_css_classes(['flat'])
        save_button.connect('clicked', self._on_save)
        
        reformat_button = Gtk.Button(label="Reformat")
        reformat_button.set_css_classes(['flat'])
        reformat_button.connect('clicked', self._on_reformat)
        
        close_button = Gtk.Button(label="Close")
        close_button.set_css_classes(['flat', 'destructive-action'])
        close_button.connect('clicked', lambda btn: self.close())
        
        button_box.append(copy_button)
        button_box.append(save_button)
        button_box.append(reformat_button)
        button_box.append(close_button)
        
        action_bar.set_center_widget(button_box)
        return action_bar

    def _on_copy(self, button):
        ClipboardManager.copy(self.code)
        self._show_toast("Code copied to clipboard!")

    def _on_save(self, button):
        dialog = Gtk.FileChooserDialog(
            title="Save Code",
            action=Gtk.FileChooserAction.SAVE,
            transient_for=self
        )
        
        dialog.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_SAVE, Gtk.ResponseType.OK
        )
        
        extension = self._get_file_extension()
        default_name = f"code{extension}"
        dialog.set_current_name(default_name)
        
        def on_response(dialog, response):
            if response == Gtk.ResponseType.OK:
                file_path = dialog.get_file().get_path()
                try:
                    with open(file_path, 'w') as f:
                        f.write(self.code)
                    self._show_toast(f"Saved to {Path(file_path).name}")
                except Exception as e:
                    self._show_error(f"Failed to save: {str(e)}")
            dialog.destroy()
        
        dialog.connect('response', on_response)
        dialog.present()

    def _on_reformat(self, button):
        from services.formatter import CodeFormatter
        formatter = CodeFormatter()
        try:
            reformatted = formatter.format(self.code, self.language)
            if reformatted != self.code:
                self.code = reformatted
                self._show_toast("Code reformatted!")
                self._refresh_code_view()
            else:
                self._show_toast("Code is already formatted")
        except Exception as e:
            self._show_error(f"Format error: {str(e)}")

    def _refresh_code_view(self):
        self._setup_ui()

    def _get_file_extension(self):
        extensions = {
            'python': '.py',
            'javascript': '.js',
            'typescript': '.ts',
            'java': '.java',
            'cpp': '.cpp',
            'c': '.c',
            'rust': '.rs',
            'go': '.go',
            'ruby': '.rb',
            'php': '.php',
            'swift': '.swift',
            'kotlin': '.kt',
            'dart': '.dart',
            'bash': '.sh',
            'html': '.html',
            'css': '.css',
            'json': '.json',
            'xml': '.xml',
            'yaml': '.yaml',
        }
        return extensions.get(self.language.lower(), '.txt')

    def _show_toast(self, message):
        overlay = Adw.ToastOverlay()
        overlay.add_toast(Adw.Toast(title=message))

    def _show_error(self, message):
        dialog = Gtk.AlertDialog()
        dialog.set_message(message)
        dialog.present(self)
