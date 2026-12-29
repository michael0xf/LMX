# check_lines.py BEFORE_NATIVE AFTER_NATIVE (haiku, 28 December 2026): checks the change of apply.py line by line, independently of apply.py.
#  1. the same files and the same line counts in both trees;
#  2. every changed line differs from the before line only by insertions; each insertion is `Module\` where Module is a module of the folder
#     (a header at column 0 in any file of the folder), placed at the start of a path (not after a letter, digit, `_`, `\` or `.`), outside a string
#     and before any `#`, and followed by an identifier (the bare name that was written under the module);
#  3. nothing is replaced or deleted.
import difflib
import os
import re
import sys

before_root, after_root = sys.argv[1], sys.argv[2]
HEADER = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*):[ \t]*$')
IDENT = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')
PREFIX = re.compile(r'[A-Za-z_][A-Za-z0-9_]*\\')


def files_of(root):
    out = []
    for dirpath, _dirs, names in os.walk(root):
        for n in names:
            if n.endswith('.lm2'):
                out.append(os.path.relpath(os.path.join(dirpath, n), root).replace(os.sep, '/'))
    return sorted(out)


def read(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8', 'surrogateescape').split('\n')


fb, fa = files_of(before_root), files_of(after_root)
print('files: before %d, after %d, same list: %s' % (len(fb), len(fa), fb == fa))
modules = set()
for rel in fb:
    for line in read(os.path.join(before_root, rel)):
        m = HEADER.match(line.rstrip('\r'))
        if m:
            modules.add(m.group(1))
print('modules of the folder: %d' % len(modules))
changed_total = 0
problems = 0
for rel in fb:
    b = read(os.path.join(before_root, rel))
    a = read(os.path.join(after_root, rel))
    if b == a:
        continue
    if len(b) != len(a):
        print('LINE COUNT DIFFERS', rel, len(b), len(a))
        problems += 1
        continue
    file_changed = 0
    prefixes = 0
    for i, (x, y) in enumerate(zip(b, a)):
        if x == y:
            continue
        file_changed += 1
        sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
        reason = None
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal':
                continue
            if tag != 'insert':
                reason = 'a %s, not an insertion' % tag
                break
            ins = y[j1:j2]
            if not PREFIX.fullmatch(ins) or ins[:-1] not in modules:
                reason = 'the insertion is not a module prefix: %r' % ins
                break
            before_ch = y[j1 - 1] if j1 > 0 else ''
            if before_ch and (before_ch.isalnum() or before_ch in '_\\.'):
                reason = 'the prefix is not at the start of a path'
                break
            if y[:j1].count('"') % 2 == 1:
                reason = 'the prefix is inside a string'
                break
            if '#' in y[:j1]:
                reason = 'the prefix is after a comment mark'
                break
            if not IDENT.match(y[j2:]):
                reason = 'no bare name follows the prefix'
                break
            prefixes += 1
        if reason:
            print('PROBLEM %s line %d: %s' % (rel, i + 1, reason))
            print('   before: %s' % x[:160])
            print('   after : %s' % y[:160])
            problems += 1
    changed_total += file_changed
    print('%-40s changed lines %4d, prefixes inserted %4d' % (rel, file_changed, prefixes))
print('changed lines in all files: %d; problems: %d' % (changed_total, problems))
