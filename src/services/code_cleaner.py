import re


class CodeCleaner:
    def __init__(self):
        pass

    def clean(self, text):
        """
        Clean extracted code text:
        - Remove line numbers
        - Fix indentation
        - Remove excessive whitespace
        - Fix common OCR errors
        """
        lines = text.split('\n')
        cleaned_lines = []
        
        for line in lines:
            cleaned_line = self._clean_line(line)
            if cleaned_line or (cleaned_lines and not cleaned_line):
                cleaned_lines.append(cleaned_line)
        
        code = '\n'.join(cleaned_lines)
        code = self._fix_indentation(code)
        code = self._fix_common_errors(code)
        
        return code.strip()

    def _clean_line(self, line):
        """Remove line numbers and leading whitespace from single line"""
        if not line:
            return ""
        
        original_indent = len(line) - len(line.lstrip())
        
        line = line.lstrip()
        
        line = re.sub(r'^\d+[\s\.|-]*', '', line)
        line = re.sub(r'^[\[\(\{]?\d+[\]\)\}]?[\s\.|-]*', '', line)
        
        line = line.rstrip()
        
        if line:
            line = ' ' * original_indent + line
        
        return line

    def _fix_indentation(self, code):
        """Detect and normalize indentation"""
        lines = code.split('\n')
        
        indent_chars = []
        for line in lines:
            if line and line[0] in ' \t':
                indent_chars.append(line[0])
        
        uses_tabs = len([c for c in indent_chars if c == '\t']) > len(indent_chars) / 2
        
        if uses_tabs:
            return code
        
        result_lines = []
        for line in lines:
            spaces = len(line) - len(line.lstrip(' '))
            if spaces > 0 and spaces % 4 != 0 and spaces % 2 == 0:
                normalized = (spaces // 2) * 4
                result_lines.append(' ' * normalized + line.lstrip())
            else:
                result_lines.append(line)
        
        return '\n'.join(result_lines)

    def _fix_common_errors(self, code):
        """Fix common OCR errors in code"""
        replacements = {
            r'\b0([A-Z])\b': r'O\1',
            r'\bI1\b': r'11',
            r'\bIl\b': r'Il',
            r'(\w)\s+([,;:])\s*': r'\1\2',
            r'\s+\n': '\n',
        }
        
        for pattern, replacement in replacements.items():
            try:
                code = re.sub(pattern, replacement, code)
            except Exception:
                pass
        
        code = self._fix_bracket_errors(code)
        
        return code

    def _fix_bracket_errors(self, code):
        """Fix misread brackets and parentheses"""
        bracket_map = {
            '(': ')',
            '{': '}',
            '[': ']'
        }
        
        replacements = {
            '(0': '(0',
            '0)': '0)',
            '{0': '{0',
            '0}': '0}',
            '[0': '[0',
            '0]': '0]',
        }
        
        for old, new in replacements.items():
            code = code.replace(old, new)
        
        return code
