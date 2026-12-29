# commander_check.py BEFORE_NATIVE AFTER_NATIVE (haiku, 28 December 2026): checks the change of apply.py line by line, independently of apply.py.
#  1. the same files and the same line counts in both trees;
#  2. for every changed line: removing `Module\` (the module's own header names of that file) from the after line gives the before line;
#  3. every inserted `Module\` stands in code: an even number of double quotes before it on the line, and no `#` before it.
import os
import re
import sys

before_root, after_root = sys.argv[1], sys.argv[2]
HEADER = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*):[ \t]*$')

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
changed_total = 0
problems = 0
for rel in fb:
    b = read(os.path.join(before_root, rel))
    a = read(os.path.join(after_root, rel))
    if b == a:
        continue
    if len(b) != len(a):
        print('LINE COUNT DIFFERS', rel, len(b), len(a)); problems += 1; continue
    headers = [m.group(1) for m in (HEADER.match(x.rstrip('\r')) for x in b) if m]
    if not headers:
        print('no module header in', rel); problems += 1; continue
    names = sorted(set(headers), key=len, reverse=True)
    file_changed = 0
    for i, (x, y) in enumerate(zip(b, a)):
        if x == y:
            continue
        file_changed += 1
        stripped = y
        inserted = 0
        for name in names:
            pat = re.compile(r'(?<![A-Za-z0-9_])' + re.escape(name) + r'\\')
            for m in pat.finditer(y):
                pos = m.start()
                if y[:pos].count('"') % 2 == 1:
                    print('INSERT INSIDE A STRING', rel, i + 1, y[:120]); problems += 1
                if '#' in y[:pos]:
                    print('INSERT AFTER A COMMENT MARK', rel, i + 1, y[:120]); problems += 1
                inserted += 1
            stripped = re.sub(r'(?<![A-Za-z0-9_])' + re.escape(name) + r'\\', '', stripped)
        if stripped != x:
            print('NOT ONLY A PREFIX', rel, i + 1); print('   before:', x[:160]); print('   after :', y[:160]); problems += 1
    changed_total += file_changed
    print('%-40s changed lines %4d (module %s)' % (rel, file_changed, ','.join(sorted(set(headers)))))
print('changed lines in all files: %d; problems: %d' % (changed_total, problems))
