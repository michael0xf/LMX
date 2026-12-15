#!/usr/bin/env python3
"""Explicit source-only migration to current prefix TYPE constructors.

The filename is retained for existing maintenance links. This tool never walks
Markdown, JSON, foreign-language comparisons, or a project implicitly. Supply
reviewed LMX source paths; without --write it only reports whether a change is
needed. Ambiguous universal-reference/Array initializers require manual review.
This is textual maintenance, not a parser or a proof of runtime acceptance.
"""
from pathlib import Path
import argparse
import re

_SUFFIX = re.compile(r'(?<![\w@])((?:[A-Za-z_]\w*[.\\])*[A-Za-z_]\w*)((?:@+|\[\](?:\([0-9]+\))?)+)')
_CONSTRUCTOR = re.compile(r'@|\[\](?:\([0-9]+\))?')
_LITERAL = re.compile(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|#[^\n]*)')


def migrate(source):
    def prefix(text):
        return _SUFFIX.sub(lambda m: ''.join(reversed(_CONSTRUCTOR.findall(m[2]))) + m[1], text)
    return ''.join(part if index % 2 else prefix(part)
                   for index, part in enumerate(_LITERAL.split(source)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='+', type=Path)
    parser.add_argument('--write', action='store_true', help='write explicitly supplied reviewed LMX files')
    args = parser.parse_args()
    for path in args.paths:
        if path.suffix not in {'.lmx', '.lm3', '.lm2', '.lm1'}:
            parser.error('Only explicit LMX source files are accepted: ' + str(path))
        old = path.read_text(encoding='utf-8')
        new = migrate(old)
        if new == old:
            print('unchanged:', path)
        elif args.write:
            path.write_text(new, encoding='utf-8')
            print('updated:', path)
        else:
            print('review required:', path)


if __name__ == '__main__':
    main()
