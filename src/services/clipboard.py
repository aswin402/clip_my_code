import subprocess
import gi
import os

gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, Gdk, GLib


class ClipboardManager:
    @staticmethod
    def copy(text):
        """Copy text to clipboard using xclip"""
        try:
            proc = subprocess.Popen(
                ['xclip', '-selection', 'clipboard'],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            proc.stdin.write(text)
            proc.stdin.close()
            proc.wait(timeout=5)
            return proc.returncode == 0
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
        except Exception as e:
            pass
        
        return False

    @staticmethod
    def paste():
        """Paste text from clipboard using xclip"""
        try:
            result = subprocess.run(
                ['xclip', '-selection', 'clipboard', '-o'],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
        except Exception:
            pass
        
        return None
