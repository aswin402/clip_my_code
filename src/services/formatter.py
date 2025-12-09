import subprocess
import tempfile
import os


class CodeFormatter:
    def __init__(self):
        self.formatters = {
            'python': self._format_python,
            'javascript': self._format_javascript,
            'typescript': self._format_typescript,
            'java': self._format_java,
            'cpp': self._format_cpp,
            'c': self._format_cpp,
            'rust': self._format_rust,
            'go': self._format_go,
            'dart': self._format_dart,
            'bash': self._format_bash,
            'html': self._format_html,
            'json': self._format_json,
        }

    def format(self, code, language):
        """
        Format code based on language
        Falls back to basic formatting if no formatter is available
        """
        language = language.lower()
        
        if language in self.formatters:
            try:
                formatted = self.formatters[language](code)
                if formatted:
                    return formatted
            except Exception as e:
                print(f"Format error for {language}: {e}")
        
        return self._basic_format(code, language)

    def _format_python(self, code):
        """Format Python code using Black"""
        try:
            result = subprocess.run(
                ['black', '-', '--quiet'],
                input=code.encode(),
                capture_output=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.decode()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        return None

    def _format_javascript(self, code):
        """Format JavaScript using Prettier"""
        return self._format_with_prettier(code, 'babel')

    def _format_typescript(self, code):
        """Format TypeScript using Prettier"""
        return self._format_with_prettier(code, 'typescript')

    def _format_with_prettier(self, code, parser):
        """Generic Prettier formatter"""
        try:
            result = subprocess.run(
                ['prettier', '--stdin-filepath', f'temp.{parser}', '--parser', parser],
                input=code.encode(),
                capture_output=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.decode()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        return None

    def _format_java(self, code):
        """Basic Java formatting (no external tool required)"""
        return self._basic_format(code, 'java')

    def _format_cpp(self, code):
        """Format C/C++ using clang-format"""
        try:
            result = subprocess.run(
                ['clang-format'],
                input=code.encode(),
                capture_output=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.decode()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        return None

    def _format_rust(self, code):
        """Format Rust using rustfmt"""
        try:
            result = subprocess.run(
                ['rustfmt'],
                input=code.encode(),
                capture_output=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.decode()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        return None

    def _format_go(self, code):
        """Format Go using gofmt"""
        try:
            result = subprocess.run(
                ['gofmt'],
                input=code.encode(),
                capture_output=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.decode()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        return None

    def _format_dart(self, code):
        """Format Dart using dartfmt"""
        try:
            result = subprocess.run(
                ['dartfmt'],
                input=code.encode(),
                capture_output=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.decode()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        return None

    def _format_bash(self, code):
        """Format Bash using shfmt"""
        try:
            result = subprocess.run(
                ['shfmt'],
                input=code.encode(),
                capture_output=True,
                timeout=5
            )
            if result.returncode == 0:
                return result.stdout.decode()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        
        return None

    def _format_html(self, code):
        """Format HTML using prettier"""
        return self._format_with_prettier(code, 'html')

    def _format_json(self, code):
        """Format JSON"""
        try:
            import json
            parsed = json.loads(code)
            return json.dumps(parsed, indent=2)
        except Exception:
            return None

    def _basic_format(self, code, language):
        """Basic formatting without external tools"""
        lines = code.split('\n')
        formatted_lines = []
        indent_level = 0
        indent_chars = 4 if language != 'bash' else 2
        
        for line in lines:
            stripped = line.strip()
            
            if not stripped:
                formatted_lines.append('')
                continue
            
            if language in ['python', 'bash', 'yaml']:
                formatted_lines.append(line)
            else:
                if stripped.startswith('}') or stripped.startswith(']') or stripped.startswith(')'):
                    indent_level = max(0, indent_level - 1)
                
                formatted_line = ' ' * (indent_level * indent_chars) + stripped
                formatted_lines.append(formatted_line)
                
                if stripped.endswith('{') or stripped.endswith('[') or stripped.endswith('('):
                    indent_level += 1
        
        return '\n'.join(formatted_lines)
