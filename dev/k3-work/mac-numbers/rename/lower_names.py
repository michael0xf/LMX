#!/usr/bin/env python3
# lower_names.py ROOT [--check] : part one of the lower-case package names (mac-numbers for opus, 25 December): Sqlite -> db.sqlite, Sodium -> crypto.sodium,
# CatalogueStore -> catalogue, and the old `Door.` written in texts outside the kernel -> door. No kernel file. Run from anywhere on a checkout (or a copy of
# its folders); it can be run again over new patches that still carry the old names, and a second run over its own output changes nothing.
#   libraries/sqlite -> libraries/db (db.lm2: `db:` with the member `sqlite:`), libraries/sodium -> libraries/crypto (crypto.lm2: `crypto:` with `sodium:`)
# --check: change nothing, print what would change. Exit 0.
import os, re, shutil, sys

ROOT = os.path.abspath(sys.argv[1])
CHECK = '--check' in sys.argv[2:]
# --sys: part two, for a kernel that has `sys.platform` and `sys.memory` (kernel 215): what a program writes of Platform and Memory goes under `sys.`
SYS = '--sys' in sys.argv[2:]
SCOPE = ('lmx-dev/libraries', 'docs/com.mtk.map', 'docs/runtime_server', 'tools', 'lmx-dev/kernel-3/programs', 'lmx-dev/kernel-3/tests')
TEXT = ('.lm2', '.lm3', '.md', '.mjs', '.js', '.py', '.sh', '.tsv', '.txt', '.defines', '.sources', '.sql', '.cmd', '.ps1')
PACKAGES = (('sqlite', 'db', 'Sqlite', 'sqlite'), ('sodium', 'crypto', 'Sodium', 'sodium'))
changed = []


def read(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()


def write(p, text):
    changed.append(os.path.relpath(p, ROOT))
    if not CHECK:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(text)


def names(text, inside=None):
    # `inside`: the package file itself, where a member names the others by `\` (they are in one Structure)
    for folder, root, old, member in PACKAGES:
        # a package is written with the dot everywhere, in its own file too (the author, 25 December): nothing hides a dotted path
        dotted = root + '.' + member
        # `Sqlite.x` (the dot of the first step) and `Sqlite\x`, also doubled in a text inside a text
        text = re.sub(r'(?<![\w.\\])import: ' + old + r'\.', 'import: ' + root + '.' + member + '.', text)
        text = re.sub(r'(?<![\w.\\])' + old + r'\.(?=[A-Za-z_])', lambda m: dotted + '\\', text)
        text = re.sub(r'(?<![\w.])' + old + r'(\\{1,8})(?=[A-Za-z_(])', lambda m: dotted + m.group(1), text)
        text = re.sub(r'(?<![\w])' + old + r'(?![\w])', lambda m: dotted, text)
    text = re.sub(r'(?<![\w])CatalogueStore(?![\w])', 'catalogue', text)
    return text


def paths(text):
    for folder, root, old, member in PACKAGES:
        text = re.sub(r'libraries/' + folder + r'/' + folder + r'\.(lm2|defines|sources)', lambda m: 'libraries/' + root + '/' + root + '.' + m.group(1), text)
        text = re.sub(r'libraries/' + folder + r'(?![\w])', 'libraries/' + root, text)
    return text


def packages(text):
    # the word of a package where a line speaks of packages: a note of a row, a recipe's `packages:`, LMX_CASE_PACKAGES
    out = []
    for line in text.split('\n'):
        if 'packages' in line or 'PACKAGES' in line:
            for folder, root, old, member in PACKAGES:
                line = re.sub(r'(?<![\w./\\-])' + folder + r'(?![\w./\\-])', root, line)
        out.append(line)
    return '\n'.join(out)


def prose(text):
    # "the package sqlite", "пакетом `sqlite`": the package is the root now
    for folder, root, old, member in PACKAGES:
        text = re.sub(r'((?:package|пакет[а-я]*) `?)' + folder + r'(?![\w./\\-])', lambda m: m.group(1) + root, text)
    return text


def system(text):
    text = re.sub(r'(?<![\w.\\])import: (Platform|Memory)\.', lambda m: 'import: sys.' + m.group(1).lower() + '.', text)
    text = re.sub(r'(?<![\w.\\])(Platform|Memory)\.(?=[a-z_])', lambda m: 'sys.' + m.group(1).lower() + '\\', text)
    # the package `door` calls the kernel by its member under sys (fable_pc's sheet)
    return re.sub(r'(?<![\w.\\])return: Door\.answered\(\)', lambda m: 'return: sys.door\\answered()', text)


def door(text):
    return re.sub(r'(?<![\w.\\])Door\.(tell|answered)(?![\w])', r'door.\1', text)


# 1. the two packages become one file a root
for folder, root, old, member in PACKAGES:
    src = os.path.join(ROOT, 'lmx-dev/libraries', folder)
    module = os.path.join(src, folder + '.lm2')
    if not os.path.isfile(module):
        continue
    text = read(module).replace('\r\n', '\n')
    head, sep, body = text.partition('\n' + old + ':\n')
    if not sep:
        sys.exit('%s: no line `%s:`' % (module, old))
    lines = [head.rstrip('\n'), '',
             '# `%s.%s`: the package `%s` and its member `%s`. Inside this file the members of `%s` are named by `\\`; a program that includes nothing writes the dot' % (root, member, root, member, root),
             root + ':', '    ' + member + ':']
    lines += [('    ' + l) if l.strip() else '' for l in body.rstrip('\n').split('\n')]
    target = os.path.join(ROOT, 'lmx-dev/libraries', root)
    whole = paths(names('\n'.join(lines) + '\n', inside=root))
    whole = whole.replace('packages: ' + folder, 'packages: ' + root)
    whole = re.sub(r'^    %s\\%s:$' % (root, member), '    %s:' % member, whole, flags=re.M)
    write(os.path.join(target, root + '.lm2'), whole)
    for dirpath, _, files in os.walk(src):
        for f in files:
            p = os.path.join(dirpath, f)
            rel = os.path.relpath(p, src)
            if rel == folder + '.lm2':
                continue
            to = os.path.join(target, re.sub(r'^' + folder + r'\.(defines|sources)$', root + r'.\1', rel))
            changed.append(os.path.relpath(to, ROOT))
            if not CHECK:
                os.makedirs(os.path.dirname(to), exist_ok=True)
                shutil.copy2(p, to)
    changed.append('removed: lmx-dev/libraries/' + folder)
    if not CHECK:
        shutil.rmtree(src)

# 2. every text in the scope; the new package files are done already and keep their own form
for top in SCOPE:
    base = os.path.join(ROOT, top)
    for dirpath, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in ('node_modules', '__pycache__', '.git')]
        for f in files:
            p = os.path.join(dirpath, f)
            rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
            if os.path.islink(p) or not f.endswith(TEXT):
                continue
            inside = None
            for folder, root, old, member in PACKAGES:
                if rel == 'lmx-dev/libraries/%s/%s.lm2' % (root, root):
                    inside = root
            try:
                text = read(p)
            except UnicodeDecodeError:
                continue
            new = prose(packages(paths(names(text, inside=inside))))
            # the package `door` answers by the kernel's word: its own file waits for the kernel (part two)
            if f.endswith(('.lm2', '.lm3')) and not rel.startswith('lmx-dev/libraries/door/'):
                new = door(new)
            # dot_import asks the form `import: K.*` of a kernel module by its inner name, which the translator does not write for a member of sys
            if SYS and rel != 'lmx-dev/kernel-3/tests/dot_import.lm2' and f.endswith(('.lm2', '.lm3', '.md', '.mjs', '.py', '.sh')):
                new = system(new)
            if new != text:
                write(p, new)

print('%s: %d files' % ('would change' if CHECK else 'changed', len(changed)))
for c in sorted(set(changed)):
    print('  ' + c)
