import gi

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')

from gi.repository import Gtk, Adw


class OptionsPanel(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.set_css_classes(['background'])
        
        preferences_group = Adw.PreferencesGroup()
        preferences_group.set_title("Options")
        
        self.auto_extract_switch = Adw.SwitchRow()
        self.auto_extract_switch.set_title("Auto Extract Code")
        self.auto_extract_switch.set_subtitle("Automatically detect and extract code")
        self.auto_extract_switch.set_active(True)
        preferences_group.add(self.auto_extract_switch)
        
        self.auto_copy_switch = Adw.SwitchRow()
        self.auto_copy_switch.set_title("Auto Copy to Clipboard")
        self.auto_copy_switch.set_subtitle("Copy extracted code automatically")
        self.auto_copy_switch.set_active(True)
        preferences_group.add(self.auto_copy_switch)
        
        self.auto_save_switch = Adw.SwitchRow()
        self.auto_save_switch.set_title("Save Screenshot Automatically")
        self.auto_save_switch.set_subtitle("Save screenshots to Pictures/CodeExtract")
        self.auto_save_switch.set_active(False)
        preferences_group.add(self.auto_save_switch)
        
        self.delay_combo = Gtk.ComboBoxText()
        self.delay_combo.append_text("No delay")
        self.delay_combo.append_text("3 seconds")
        self.delay_combo.append_text("5 seconds")
        self.delay_combo.append_text("10 seconds")
        self.delay_combo.set_active(0)
        self.delay_combo.set_halign(Gtk.Align.END)
        
        delay_row = Adw.ActionRow()
        delay_row.set_title("Capture Delay")
        delay_row.set_subtitle("Wait before capturing screenshot")
        delay_row.add_suffix(self.delay_combo)
        preferences_group.add(delay_row)
        
        self.append(preferences_group)

    def get_auto_extract(self):
        return self.auto_extract_switch.get_active()

    def get_auto_copy(self):
        return self.auto_copy_switch.get_active()

    def get_auto_save_screenshot(self):
        return self.auto_save_switch.get_active()

    def get_delay(self):
        active = self.delay_combo.get_active()
        delays = [0, 3, 5, 10]
        return delays[active] if active >= 0 else 0
