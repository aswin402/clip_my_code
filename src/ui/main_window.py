import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw
from .screenshot_page import ScreenshotPage


class MainWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        self.set_title("Code Extract Screenshot")
        self.set_default_size(1000, 700)
        self.set_modal(False)
        
        header_bar = Adw.HeaderBar()
        screenshot_page = ScreenshotPage()
        
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        box.append(header_bar)
        box.append(screenshot_page)
        
        self.set_content(box)
