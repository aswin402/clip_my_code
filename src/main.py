import sys
import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw, Gio, GLib
from ui.main_window import MainWindow


class CodeExtractApplication(Adw.Application):
    def __init__(self):
        super().__init__(
            application_id='org.gnome.CodeExtract',
            flags=Gio.ApplicationFlags.DEFAULT_FLAGS
        )
        self.connect('activate', self.on_activate)
        self.set_accels_for_action('app.quit', ['<primary>q'])

    def on_activate(self, app):
        win = MainWindow(application=app)
        win.present()


def main(version):
    app = CodeExtractApplication()
    return app.run(sys.argv)


if __name__ == '__main__':
    main('1.0.0')
