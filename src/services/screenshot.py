import subprocess
import tempfile
import os
from pathlib import Path
from datetime import datetime


class ScreenshotService:
    def __init__(self):
        self.temp_dir = tempfile.gettempdir()

    def capture(self, capture_type='area'):
        """
        Capture screenshot using GNOME portal or fallback methods.
        capture_type: 'area', 'window', or 'fullscreen'
        Returns: path to screenshot file or None on failure
        """
        try:
            screenshot_path = self._generate_temp_path()
            
            if self._try_gnome_portal(capture_type, screenshot_path):
                return screenshot_path
            
            if self._try_gnome_screenshot(capture_type, screenshot_path):
                return screenshot_path
            
            if self._try_ffmpeg(capture_type, screenshot_path):
                return screenshot_path
            
            return None
        
        except Exception as e:
            print(f"Screenshot error: {e}")
            return None

    def _generate_temp_path(self):
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        return os.path.join(self.temp_dir, f'screenshot_{timestamp}.png')

    def _try_gnome_portal(self, capture_type, output_path):
        """Try using GNOME's D-Bus screenshot portal"""
        try:
            if capture_type == 'area':
                cmd = [
                    'dbus-send',
                    '--session',
                    '--print-reply=literal',
                    '/org/freedesktop/portal/desktop',
                    'org.freedesktop.portal.Screenshot.Screenshot',
                    'string:"'
                ]
            else:
                return False
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                timeout=10
            )
            
            if result.returncode == 0 and os.path.exists(output_path):
                return True
            
            return False
        except Exception:
            return False

    def _try_gnome_screenshot(self, capture_type, output_path):
        """Try using gnome-screenshot command"""
        try:
            cmd = ['gnome-screenshot', '-f', output_path]
            
            if capture_type == 'area':
                cmd.insert(1, '-a')
            elif capture_type == 'window':
                cmd.insert(1, '-w')
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                timeout=60
            )
            
            if result.returncode == 0 and os.path.exists(output_path):
                return True
            
            return False
        except Exception as e:
            print(f"gnome-screenshot error: {e}")
            return False

    def _try_ffmpeg(self, capture_type, output_path):
        """Fallback to ffmpeg screen capture"""
        try:
            if capture_type == 'area':
                return self._ffmpeg_area_capture(output_path)
            elif capture_type == 'window':
                return self._ffmpeg_window_capture(output_path)
            else:
                return self._ffmpeg_fullscreen_capture(output_path)
        except Exception:
            return False

    def _ffmpeg_fullscreen_capture(self, output_path):
        """Capture full screen with ffmpeg"""
        try:
            display = os.environ.get('DISPLAY', ':0')
            
            cmd = [
                'ffmpeg',
                '-f', 'x11grab',
                '-i', display,
                '-vframes', '1',
                '-y',
                '-loglevel', 'error',
                output_path
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                timeout=10
            )
            
            return result.returncode == 0 and os.path.exists(output_path)
        except Exception as e:
            print(f"FFmpeg fullscreen error: {e}")
            return False

    def _ffmpeg_window_capture(self, output_path):
        """Capture active window with ffmpeg (fallback to fullscreen)"""
        try:
            display = os.environ.get('DISPLAY', ':0')
            
            cmd = [
                'ffmpeg',
                '-f', 'x11grab',
                '-i', display,
                '-vframes', '1',
                '-y',
                '-loglevel', 'error',
                output_path
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                timeout=10
            )
            
            return result.returncode == 0 and os.path.exists(output_path)
        except Exception as e:
            print(f"FFmpeg window capture error: {e}")
            return False

    def _ffmpeg_area_capture(self, output_path):
        """Interactive area selection with ffmpeg"""
        try:
            display = os.environ.get('DISPLAY', ':0')
            
            cmd = [
                'ffmpeg',
                '-f', 'x11grab',
                '-i', display,
                '-vframes', '1',
                '-y',
                '-loglevel', 'error',
                output_path
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                timeout=10
            )
            
            return result.returncode == 0 and os.path.exists(output_path)
        except Exception as e:
            print(f"FFmpeg area capture error: {e}")
            return False
