import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw


class BottomBar(Gtk.ActionBar):
    def __init__(self):
        super().__init__()
        self.set_css_classes(['background'])
        
        button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        button_box.set_halign(Gtk.Align.END)
        
        cancel_button = Gtk.Button(label="Cancel")
        cancel_button.set_css_classes(['flat'])
        cancel_button.connect('clicked', self._on_cancel)
        
        self.capture_button = Gtk.Button(label="Capture & Extract")
        self.capture_button.set_css_classes(['suggested-action', 'pill'])
        self.capture_button.set_tooltip_text("Take a screenshot and extract code")
        
        button_box.append(cancel_button)
        button_box.append(self.capture_button)
        
        self.set_center_widget(button_box)

    def connect_capture_handler(self, handler):
        self.capture_button.connect('clicked', lambda btn: handler())

    def _on_cancel(self, button):
        window = button.get_root()
        if window:
            window.close()
