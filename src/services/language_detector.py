import re


class LanguageDetector:
    def __init__(self):
        self.patterns = {
            'python': [
                r'^\s*(def|class|import|from|if\s+__name__)',
                r'(lambda|yield|async def)',
                r'(\.py|#.*)',
                r'(print\(|range\(|len\()',
            ],
            'javascript': [
                r'(function|const|let|var)\s+\w+\s*[=\(]',
                r'(=>|this\.|\.prototype)',
                r'(console\.(log|error)|require\(|import\s+)',
                r'(async|await|Promise)',
            ],
            'typescript': [
                r':\s*(string|number|boolean|interface|type)',
                r'<\w+>|interface\s+\w+',
                r'(export|import).*from',
                r'\.ts',
            ],
            'java': [
                r'(public|private|static)\s+(class|interface|void|String)',
                r'(import\s+java|extends|implements)',
                r'(package\s+|@Override)',
                r'\.java',
            ],
            'cpp': [
                r'(#include|using namespace|void|int\s+main)',
                r'(std::|vector<|map<)',
                r'(nullptr|auto\s+\*)',
                r'\.cpp|\.h',
            ],
            'c': [
                r'(#include|void|int\s+main|char\s+\*)',
                r'(printf|scanf|malloc|free)',
                r'(struct\s+\w+)',
                r'\.c|\.h',
            ],
            'rust': [
                r'(fn\s+\w+|let\s+(mut\s+)?\w+)',
                r'(impl\s+\w+|trait\s+)',
                r'(Result<|Option<)',
                r'(match\s+|unwrap\(\))',
            ],
            'go': [
                r'(package\s+|import\s*\()',
                r'(func\s+\w+|error\s+interface)',
                r'(defer\s+|go\s+)',
                r'\.go',
            ],
            'ruby': [
                r'(def\s+\w+|class\s+\w+)',
                r'(do\s+\||puts|require)',
                r'(:[\w_]+|@\w+)',
                r'\.rb',
            ],
            'php': [
                r'<\?php|<\?',
                r'(\$\w+|\$_[A-Z]+)',
                r'(function|public|private|class)',
                r'->|=>\|',
            ],
            'swift': [
                r'(func|let|var|class|struct)',
                r'(\?:|!:|->)',
                r'(import|@IBAction)',
                r'\.swift',
            ],
            'kotlin': [
                r'(fun\s+\w+|val|var)',
                r'(class|object|interface)',
                r'(?.:|!!|?:)',
                r'\.kt',
            ],
            'dart': [
                r'(void|int|String|bool)\s+\w+',
                r'(class|interface)',
                r'(import|library)',
                r'\.dart',
            ],
            'bash': [
                r'^#!/bin/bash',
                r'(\$\{|for\s+in|if\s+\[\[)',
                r'(echo|grep|sed|awk)',
                r'\.sh',
            ],
            'html': [
                r'<!DOCTYPE|<html|<head|<body',
                r'<(div|p|span|a|button)',
                r'</\w+>',
            ],
            'css': [
                r'[.#]\w+\s*\{',
                r'(color|background|margin|padding):',
                r'@media|@import',
            ],
            'json': [
                r'^\s*[{\[]',
                r'"\s*:\s*',
                r'}\s*$',
            ],
            'xml': [
                r'<\?xml|<!DOCTYPE',
                r'<\w+[^>]*>',
                r'</\w+>',
            ],
            'yaml': [
                r'^\s*\w+:',
                r'^\s*-\s+',
                r'(true|false|null)',
            ],
            'sql': [
                r'(SELECT|INSERT|UPDATE|DELETE)',
                r'(FROM|WHERE|JOIN|GROUP BY)',
                r'(CREATE TABLE|ALTER TABLE)',
            ],
        }

    def detect(self, code):
        """
        Detect programming language from code
        Returns: language name or 'plaintext' if unknown
        """
        if not code:
            return 'plaintext'
        
        scores = {}
        
        for language, patterns in self.patterns.items():
            score = 0
            for pattern in patterns:
                try:
                    matches = len(re.findall(pattern, code, re.MULTILINE | re.IGNORECASE))
                    score += matches
                except Exception:
                    pass
            
            if score > 0:
                scores[language] = score
        
        if not scores:
            return 'plaintext'
        
        detected = max(scores, key=scores.get)
        return detected
