# coder: facts about two documentation packets and the working tree (read-only): timestamps, the tree's files of a
# packet directory that the packet does not hold, the files where the packets disagree with the tree and with each
# other, and the layout of the documentation parts.
#   python -I packet_facts.py REPO P2_DIR P3_DIR
import hashlib
import os
import subprocess
import sys
import time

repo, p2, p3 = sys.argv[1:4]


def files_under(root):
    found = []
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d != '.git')
        for name in sorted(names):
            found.append(os.path.join(folder, name))
    return found


def stamp(path):
    return time.strftime('%m-%d %H:%M', time.localtime(os.path.getmtime(path)))


def span(title, paths, depth=3):
    times = [stamp(path) for path in paths]
    print('%-44s %5d files  %s .. %s' % (title, len(paths), min(times) if times else '-', max(times) if times else '-'))


def rel(full, root):
    return os.path.relpath(full, root).replace('\\', '/')


def digest(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


f2, f3 = files_under(p2), files_under(p3)
set2 = set(rel(f, p2) for f in f2)
set3 = set(rel(f, p3) for f in f3)
print('== timestamps')
span('packet 2, all', f2)
span('packet 2, docs/core_catalog', [f for f in f2 if rel(f, p2).startswith('docs/')])
span('packet 2, third_party', [f for f in f2 if rel(f, p2).startswith('third_party/')])
span('packet 3, all', f3)
span('packet 3, docs', [f for f in f3 if rel(f, p3).startswith('docs/')])
span('packet 3, third_party', [f for f in f3 if rel(f, p3).startswith('third_party/')])
bundle = os.path.join(repo, 'third_party/lmx_c99_compact')
tree_bundle = files_under(bundle)
span('tree, third_party/lmx_c99_compact', tree_bundle)
tracked = set(subprocess.run(['git', '-C', repo, 'ls-files', 'third_party/lmx_c99_compact'], capture_output=True, text=True, encoding='utf-8').stdout.splitlines())
status = subprocess.run(['git', '-C', repo, 'status', '--porcelain', '--untracked-files=all', '--third_party', 'docs', 'README.ru.md', 'CMakeLists.txt', '.gitattributes'], capture_output=True, text=True, encoding='utf-8').stdout.splitlines()
modified = [line[3:] for line in status if line.startswith(' M ') or line.startswith(' M')]
untracked = [line[3:] for line in status if line.startswith('?? ')]
span('tree, modified tracked (third_party/docs)', [os.path.join(repo, p) for p in modified if p.startswith('third_party/')])
span('tree, untracked new files (third_party)', [os.path.join(repo, p) for p in untracked if p.startswith('third_party/')])
print('tree: tracked under the bundle', len(tracked), '| modified', len([p for p in modified if p.startswith('third_party/')]), '| untracked', len([p for p in untracked if p.startswith('third_party/')]))
print('status lines not under third_party:', [line for line in status if 'third_party/' not in line])

print('== the tree under the bundle against packet 3')
tree_set = set(rel(f, repo) for f in tree_bundle)
print('tree files not in packet 3:', len(tree_set - set3), sorted(tree_set - set3)[:12])
print('packet 3 files not in the tree:', len(set3 - tree_set), sorted(set3 - tree_set)[:12])
print('tracked at HEAD and not in packet 3:', len([p for p in tracked if 'third_party/lmx_c99_compact/' + p.split('third_party/lmx_c99_compact/', 1)[1] in tree_set and p not in set3]) if False else len([p for p in tracked if p not in set3]))

print('== packet 2 against the tree and packet 3 (third_party)')
both = sorted(p for p in set2 & set3 if p.startswith('third_party/'))
same = [p for p in both if digest(os.path.join(p2, p)) == digest(os.path.join(p3, p))]
print('third_party files in both packets', len(both), '| equal in the two packets', len(same))
for p in both:
    if p in same:
        continue
    a, b = digest(os.path.join(p2, p)), digest(os.path.join(p3, p))
    t = digest(os.path.join(repo, p)) if os.path.isfile(os.path.join(repo, p)) else 'absent'
    print('   differs: %s | tree=%s | p2=%s | p3=%s | tree==p3: %s' % (p, t[:10], a[:10], b[:10], t == b))
only2 = sorted(p for p in (set2 - set3) if p.startswith('third_party/'))
print('third_party files only in packet 2:', len(only2), only2[:10])
for p in only2:
    t = digest(os.path.join(repo, p)) if os.path.isfile(os.path.join(repo, p)) else 'absent'
    print('   only p2: %s | in tree: %s | equal: %s' % (p, t != 'absent', t == digest(os.path.join(p2, p))))

print('== documentation parts')
for title, packet, names in (('packet 2', p2, set2), ('packet 3', p3, set3)):
    docs = sorted(p for p in names if p.startswith('docs/'))
    groups = {}
    for p in docs:
        parts = p.split('/')
        key = '/'.join(parts[:3]) if len(parts) > 3 else p.rsplit('/', 1)[0]
        groups[key] = groups.get(key, 0) + 1
    print(title, 'docs files', len(docs))
    for key in sorted(groups):
        print('   %5d  %s' % (groups[key], key))
    exts = {}
    for p in docs:
        ext = p.rsplit('.', 1)[-1] if '.' in p.rsplit('/', 1)[-1] else '-'
        exts[ext] = exts.get(ext, 0) + 1
    print('   by extension', sorted(exts.items(), key=lambda item: -item[1]))
    print('   files outside docs/ and third_party/:', sorted(p for p in names if not p.startswith('docs/') and not p.startswith('third_party/')))
print('root of the repository:', sorted(n for n in os.listdir(repo) if os.path.isfile(os.path.join(repo, n))))
