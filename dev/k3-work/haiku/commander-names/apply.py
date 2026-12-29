#!/usr/bin/env python3
# apply.py ROOT [--check]   (haiku, 28 December 2026: opus's order for the release of 231; no part of the product)
#
# ROOT is the folder of the Commander's modules (docs/com.mtk.map/lmx_commander/native). The script finds the doubled names itself:
# a name that a module declares at its own level (a child group at four spaces under its header `Module:` at column 0) AND gets from
# a module it imports (`import: @Other`; the children of Other's header). 231 refuses the bare name (LMX_semantics 5.4.1 and 7.1: the
# name is declared more than once at this level); 230 took the module's own one. The fix writes the bare first step of the OWN name by
# its module: `State\mode` -> `NcGpsUi\State\mode`, `session\busy()` -> `NcGpsUi\session\busy()`.
#
# Changed: only a name that is the first step of a path (followed by `\`) or a call (followed by `(`), and not inside a string or a
# comment, not after `\` or `.` or `(i)`, and not where a block nested in the module declares a local (or a group) of that name: that
# block's own name stands. A qualified step is no bare one, so a second run changes nothing (idempotent). The files are written in
# place (their line ends and bytes are kept); --check only reports. One line a file, then the totals, then the bare uses left (for a
# reading: a bare value use of a doubled name is not a path and is not changed; it is listed).
import os
import re
import sys

HEADER = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*):[ \t]*$')
IMPORT = re.compile(r'^\s*import:\s*@([A-Za-z_][A-Za-z0-9_]*)\s*$')
CHILD = re.compile(r'^    ([A-Za-z_][A-Za-z0-9_]*):')
GROUP_DECL = re.compile(r'^(\s*)([A-Za-z_][A-Za-z0-9_]*):(?!=)')
VAR_DECL = re.compile(r'^(\s*)([A-Za-z_][A-Za-z0-9_]*)\s+:(?!=)')
KEYWORDS = {'import', 'include', 'return', 'end', 'packages', 'if', 'else', 'while', 'select', 'break', 'continue', 'layout'}


def read_file(path):
    with open(path, 'rb') as f:
        raw = f.read()
    return raw.decode('utf-8', 'surrogateescape').split('\n')


def write_file(path, lines):
    data = '\n'.join(lines).encode('utf-8', 'surrogateescape')
    with open(path, 'wb') as f:
        f.write(data)


def indent_of(text):
    return len(text) - len(text.lstrip(' '))


def is_blank_or_comment(text):
    stripped = text.strip()
    return not stripped or stripped.startswith('#')


def code_mask(line):
    """True where the character is code: not inside a double-quoted string or a character literal, and before any comment mark."""
    mask = []
    i, n = 0, len(line)
    quote = None
    while i < n:
        c = line[i]
        if quote:
            mask.append(False)
            if c == '\\' and i + 1 < n:
                mask.append(False)
                i += 2
                continue
            if c == quote:
                quote = None
            i += 1
            continue
        if c in ('"', "'"):
            quote = c
            mask.append(False)
            i += 1
            continue
        if c == '#':
            mask.extend([False] * (n - i))
            break
        mask.append(True)
        i += 1
    return mask


def find_modules(root):
    """module name -> its first entry; entries: every header at column 0 of every .lm2 under root (a name may head more than one file:
    an alternative of the build, keyboard.lm2 or keyboard_off.lm2; each file is fixed on its own)."""
    modules = {}
    entries = []
    files = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for name in sorted(filenames):
            if name.endswith('.lm2'):
                files.append(os.path.join(dirpath, name))
    for path in files:
        lines = read_file(path)
        headers = [(i, HEADER.match(line.rstrip('\r')).group(1)) for i, line in enumerate(lines) if HEADER.match(line.rstrip('\r'))]
        for k, (start, name) in enumerate(headers):
            end = headers[k + 1][0] if k + 1 < len(headers) else len(lines)
            own, imports = set(), set()
            for j in range(start + 1, end):
                text = lines[j].rstrip('\r')
                m = CHILD.match(text)
                if m and m.group(1) not in KEYWORDS:
                    own.add(m.group(1))
                m = IMPORT.match(text)
                if m:
                    imports.add(m.group(1))
            entry = {'name': name, 'file': path, 'own': own, 'imports': imports, 'start': start, 'end': end, 'lines': lines}
            entries.append(entry)
            modules.setdefault(name, entry)
    # the names of a module are those of all its declarations (a module in two files: its alternatives)
    for entry in entries:
        entry['own_all'] = set().union(*[e['own'] for e in entries if e['name'] == entry['name']])
    return modules, entries


def doubled_of(module, modules):
    names = set()
    for imported in module['imports']:
        if imported != module['name'] and imported in modules:
            names |= module['own_all'] & modules[imported]['own_all']
    return names


def rewrite_module(module, doubled, lines):
    """the changed lines of one module (in place in lines); returns (changed line numbers, occurrences, bare uses left)."""
    name = module['name']
    changed, occurrences, bare_left = set(), 0, []
    shadows = []          # (kind, indent, name): a group ends where its block does, a local where its block does
    for j in range(module['start'] + 1, module['end']):
        text = lines[j].rstrip('\r')
        if is_blank_or_comment(text):
            continue
        ind = indent_of(text)
        # a nested group ends where its block does (a line at its own indent or less); a nested local stands to the end of its block
        shadows = [s for s in shadows if (s[0] == 'group' and ind > s[1]) or (s[0] == 'local' and ind >= s[1])]
        mask = code_mask(text)
        hits = []
        for d in sorted(doubled):
            if any(s[2] == d for s in shadows):
                continue
            for m in re.finditer(r'(?<![A-Za-z0-9_])' + re.escape(d) + r'(?![A-Za-z0-9_])', text):
                pos = m.start()
                if not mask[pos]:
                    continue
                before = text[pos - 1] if pos > 0 else ''
                if before in ('\\', '.') or text[max(0, pos - 3):pos] == '(i)':
                    continue
                after = text[m.end():m.end() + 1]
                if after in ('\\', '('):
                    hits.append((pos, d))
                elif not re.match(r'\s*:', text[m.end():]):
                    # a bare value use (not a path, not a call, not a declaration): not changed, listed for reading
                    bare_left.append((j + 1, d))
        if hits:
            for pos, d in sorted(hits, reverse=True):
                text = text[:pos] + name + '\\' + text[pos:]
                occurrences += 1
            lines[j] = text + ('\r' if lines[j].endswith('\r') else '')
            changed.add(j + 1)
        # a declaration of a local or a group of a doubled name in a block nested in the module (not at its own level, four spaces)
        g = GROUP_DECL.match(text)
        v = VAR_DECL.match(text)
        if g and g.group(2) in doubled and ind > 4:
            shadows.append(('group', ind, g.group(2)))
        elif v and v.group(2) in doubled and ind > 4:
            shadows.append(('local', ind, v.group(2)))
    return changed, occurrences, bare_left


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check = '--check' in sys.argv
    if len(args) != 1:
        print('usage: apply.py ROOT [--check]', file=sys.stderr)
        return 2
    root = args[0]
    modules, entries = find_modules(root)
    files_changed, lines_changed, occurrences_total = 0, 0, 0
    shared_lines = {}
    for m in entries:
        shared_lines.setdefault(m['file'], m['lines'])
    for m in entries:
        name = m['name']
        doubled = doubled_of(m, modules)
        if not doubled:
            continue
        lines = shared_lines[m['file']]
        changed, occurrences, bare_left = rewrite_module(m, doubled, lines)
        rel = os.path.relpath(m['file'], root).replace(os.sep, '/')
        if changed:
            print('%s: module %s, %d lines changed, %d occurrences (names: %s)' % (
                rel, name, len(changed), occurrences, ', '.join(sorted(doubled))))
            occurrences_total += occurrences
            lines_changed += len(changed)
        if bare_left:
            print('  bare uses of a doubled name left in %s (not a path or a call; listed for reading): %s' % (
                rel, ', '.join('line %d %s' % x for x in bare_left[:12]) + (' ...' if len(bare_left) > 12 else '')))
    files_changed = 0
    for path, lines in shared_lines.items():
        original = read_file(path)
        if original != lines:
            files_changed += 1
            if not check:
                write_file(path, lines)
    print('totals: %d files changed, %d lines changed, %d occurrences%s' % (
        files_changed, lines_changed, occurrences_total, ' (check only, nothing written)' if check else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
