"""Project the declarations used by a receiver, preserving the source text."""

from functools import cache
import json
from pathlib import Path
import re

LIB = Path(__file__).resolve().parents[1]
ROOT = LIB.parents[3]
VARIANTS = [(item['name'], v) for item in json.loads((LIB/'catalog.json').read_text())
            for v in item['variants']]
TEXT, LOCATION = {}, {}
for path in sorted((LIB/'src').rglob('*.lmx')):
    source = path.read_text()
    starts = list(re.finditer(r'^(?![ #\s])(\S+?)[ \t]*:.*$', source, re.M))
    for i, match in enumerate(starts):
        key = match[1]
        if key in ('const', 'independent'):
            key = match[0].split()[1].rstrip(':')
        if key in TEXT:
            raise ValueError('duplicate declaration ' + key)
        end = starts[i + 1].start() if i + 1 < len(starts) else len(source)
        TEXT[key] = source[match.start():end].rstrip()
        LOCATION[key] = (path.relative_to(LIB).as_posix(), source.count('\n', 0, match.start()) + 1)


def code(text):
    return re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*', '', text)


@cache
def references(key):
    if key == 'FxThrows':
        return []  # failure names, including the homonym FxPredicate
    text = code(TEXT[key])
    text = re.sub(r'^\s*throws:.*$', lambda m: ' FxThrows' if 'FxThrows' in m[0] else '', text, flags=re.M)
    text = re.sub(r'\bthrow:\s*\w+', '', text)
    names = set(re.findall(r'(?<![\\.\w])\w+', text))
    return sorted(k for k in names.intersection(TEXT) - {key}
                  if k[0].isupper() or k in ('stopFirst', 'extendFirst', 'unbounded')
                  or re.search(r'@' + re.escape(k) + r'\b', text))


def closure(key):
    groups, seen = [], set()

    def visit(name):
        if name in seen:
            return
        seen.add(name)
        for dep in references(name):
            visit(dep)
        groups.append(name)
    visit(key)
    return groups


def probe(lines):
    return 'Probe:\n    return: int\n    run:\n' + ''.join('        ' + s + '\n' for s in lines)
