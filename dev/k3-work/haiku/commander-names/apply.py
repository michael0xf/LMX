#!/usr/bin/env python3
# apply.py ROOT [--check]   (haiku, 28 December 2026: opus's order for the release of 231; no part of the product)
#
# ROOT is the folder of the Commander's modules (docs/com.mtk.map/lmx_commander/native). 231 refuses a bare first step of a name that its
# module's level meets more than once: "the name is declared more than once at this level; write (i)name NAME" (LMX_semantics 5.4.1, 7.1).
# The level of a module holds its own declarations (child groups at four spaces under the header `Module:` at column 0) and the names of each
# `import: @Other`, and of the imports of Other too (NcGpsUi sees NcGrid's `filter` through `import: @NcGpsPlan`). A declaration is identified
# by its module and its name, so the same declaration reached twice counts once. For each doubled name the bare first step is written by:
#   - its own module, when the module declares the name itself: `State\mode` -> `NcGpsUi\State\mode`;
#   - else the one direct import that declares the name itself: `filter\set(line)` -> `NcGpsPlan\filter\set(line)` (230 took that one);
#   - else (two direct imports declare it) nothing is written: the script reports it.
# Changed: only a bare first step (followed by `\` or `(`), outside strings and comments, not after `\`, `.` or `(i)`, and not where a block
# nested in the module declares a local or a group of that name. Idempotent: a second run changes nothing. --check only reports.
import os
import re
import sys

HEADER = re.compile(r'^(?:[a-z_][A-Za-z0-9_]*\.)*([A-Za-z_][A-Za-z0-9_]*):[ \t]*$')
IMPORT = re.compile(r'^\s*import:\s*@(?:[a-z_][A-Za-z0-9_]*\.)*([A-Za-z_][A-Za-z0-9_]*)\s*$')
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
    """modules: name -> the first entry of that name; entries: every header at column 0 of every .lm2 under root. A name may head more than one
    file (an alternative of the build, keyboard.lm2 or keyboard_off.lm2): its own names and imports are the union over its files."""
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
            entries.append({'name': name, 'file': path, 'own': own, 'imports': imports, 'start': start, 'end': end, 'lines': lines})
    own_all, imports_all = {}, {}
    for e in entries:
        own_all.setdefault(e['name'], set()).update(e['own'])
        imports_all.setdefault(e['name'], set()).update(e['imports'])
    modules = {}
    for e in entries:
        e['own_all'] = own_all[e['name']]
        e['imports_all'] = imports_all[e['name']]
        modules.setdefault(e['name'], e)
    return modules, entries


def visible(name, modules, memo, stack=()):
    """the declarations (module, name) that reach the level of `name`: its own names and, through its imports, the names of the imports too."""
    if name in memo:
        return memo[name]
    if name in stack or name not in modules:
        return frozenset()
    m = modules[name]
    out = set((name, n) for n in m['own_all'])
    for x in m['imports_all']:
        out |= visible(x, modules, memo, stack + (name,))
    memo[name] = frozenset(out)
    return memo[name]


def level_of(module, modules, memo):
    """the names of the module's level that are met more than once, each with the module whose bare first step is written.
    Returns (prefix: name -> module, unresolved: [(name, direct imports that declare it, declarations)])."""
    name = module['name']
    decls = {}
    for n in module['own_all']:
        decls.setdefault(n, set()).add(name)
    for x in module['imports_all']:
        if x == name or x not in modules:
            continue
        for (d, n) in visible(x, modules, memo):
            decls.setdefault(n, set()).add(d)
    prefix, unresolved = {}, []
    for n, ds in sorted(decls.items()):
        if len(ds) < 2:
            continue
        if n in module['own_all']:
            prefix[n] = name
            continue
        direct = sorted(x for x in module['imports_all'] if x in modules and n in modules[x]['own_all'])
        if len(direct) == 1:
            prefix[n] = direct[0]
        else:
            unresolved.append((n, direct, sorted(ds)))
    return prefix, unresolved


def rewrite_module(module, prefix, lines):
    """writes the prefix before each bare first step of the doubled names in the module's own lines (in place in lines).
    Returns (changed line numbers, occurrences, bare value uses left, occurrences per name)."""
    changed, occurrences, bare_left, used = set(), 0, [], {}
    shadows = []          # (kind, indent, name): a nested group ends where its block does; a nested local stands to the end of its block
    for j in range(module['start'] + 1, module['end']):
        text = lines[j].rstrip('\r')
        if is_blank_or_comment(text):
            continue
        ind = indent_of(text)
        shadows = [s for s in shadows if (s[0] == 'group' and ind > s[1]) or (s[0] == 'local' and ind >= s[1])]
        mask = code_mask(text)
        hits = []
        for d in sorted(prefix):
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
                text = text[:pos] + prefix[d] + '\\' + text[pos:]
                occurrences += 1
                used[d] = used.get(d, 0) + 1
            lines[j] = text + ('\r' if lines[j].endswith('\r') else '')
            changed.add(j + 1)
        g = GROUP_DECL.match(text)
        v = VAR_DECL.match(text)
        if g and g.group(2) in prefix and ind > 4:
            shadows.append(('group', ind, g.group(2)))
        elif v and v.group(2) in prefix and ind > 4:
            shadows.append(('local', ind, v.group(2)))
    return changed, occurrences, bare_left, used


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check = '--check' in sys.argv
    if len(args) != 1:
        print('usage: apply.py ROOT [--check]', file=sys.stderr)
        return 2
    root = args[0]
    modules, entries = find_modules(root)
    memo = {}
    shared_lines = {}
    for m in entries:
        shared_lines.setdefault(m['file'], m['lines'])
    lines_changed, occurrences_total = 0, 0
    outside = set()
    for m in entries:
        outside |= set(x for x in m['imports_all'] if x not in modules)
        prefix, unresolved = level_of(m, modules, memo)
        rel = os.path.relpath(m['file'], root).replace(os.sep, '/')
        for n, direct, ds in unresolved:
            print('%s: module %s: %s is declared by %s; two direct imports declare it (%s): not written, to decide' % (
                rel, m['name'], n, ', '.join(ds), ', '.join(direct)))
        if not prefix:
            continue
        lines = shared_lines[m['file']]
        changed, occurrences, bare_left, used = rewrite_module(m, prefix, lines)
        if changed:
            print('%s: module %s, %d lines changed, %d occurrences (names: %s)' % (
                rel, m['name'], len(changed), occurrences, ', '.join('%s->%s' % (n, prefix[n]) for n in sorted(used))))
            occurrences_total += occurrences
            lines_changed += len(changed)
        if bare_left:
            print('  bare value uses of a doubled name left in %s (not a path or a call; listed for reading): %s' % (
                rel, ', '.join('line %d %s' % x for x in bare_left[:12]) + (' ...' if len(bare_left) > 12 else '')))
    if outside:
        print('imports of modules outside this folder (their names are not checked here): %s' % ', '.join(sorted(outside)))
    files_changed = 0
    for path, lines in shared_lines.items():
        if read_file(path) != lines:
            files_changed += 1
            if not check:
                write_file(path, lines)
    print('totals: %d files changed, %d lines changed, %d occurrences%s' % (
        files_changed, lines_changed, occurrences_total, ' (check only, nothing written)' if check else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
