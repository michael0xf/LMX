#!/usr/bin/env python3
"""removal_trial.py BASE TARGETS OUT (helper, 23 December 2026): a TRIAL removal, written as a patch over 06613c4ca, not applied to main.

BASE: an export of commit 06613c4ca (git archive of lmx-dev/kernel-3/kernel, lmx-dev/kernel-3/tests and tools/lmx_dev).
TARGETS: a TSV with the columns file, line, group, method (the methods written as left over).
OUT: removal.patch (paths of the repository; check it with git apply --cached against 06613c4ca), removal.txt (the list),
new/ (the changed files).

Rule: a target is removed only when every reference to it (in code, in a declaration, in tests or tools) is inside the removal;
a target with a reference that stays is kept and its reference is named. The removal then takes every callee whose every caller
is removed (the cascade); a group left empty goes too.
"""
import collections
import difflib
import os
import re
import sys

BLOCK = re.compile(r'^([A-Za-z_][A-Za-z0-9_]*):\s*$')
# keywords and type names written as `name:` lines are not blocks: `else:` inside a method body made it look like a group (helper, 23 Dec)
KEYWORDS = {'else', 'if', 'while', 'return', 'size_t', 'int', 'ldouble', 'byte', 'char', 'uint', 'void', 'bool', 'double', 'float', 'long', 'short', 'uintptr_t', 'uint8_t', 'uint16_t', 'uint32_t', 'uint64_t', 'int8_t', 'int16_t', 'int32_t', 'int64_t', 'ssize_t'}
# every pair `a\b` starting at an identifier (overlapping: in `M\g\m` both `M\g` and `g\m` are found)
# (one or two backslashes: a path written inside a string of generated text is `GraphPut\\put\\release`, with two)
PAIR = re.compile(r'(?<![A-Za-z0-9_])(?=([A-Za-z_][A-Za-z0-9_]*)\\{1,2}([A-Za-z_][A-Za-z0-9_]*))')
KERNEL = 'lmx-dev/kernel-3/kernel/'


def indent(line):
    return len(line) - len(line.lstrip(' '))


def is_comment(line):
    return line.lstrip().startswith('#')


def is_code(line):
    s = line.strip()
    return bool(s) and not s.startswith('#')


def blocks_of(lines):
    """every line that is `name:` alone: its extent (up to the next code line at its indent or less, without trailing comments),
    its parent (the nearest enclosing block) and its children"""
    out = []
    for i, line in enumerate(lines):
        if is_code(line):
            m = BLOCK.match(line.strip())
            if m and m.group(1) not in KEYWORDS:
                out.append({'name': m.group(1), 'start': i, 'indent': indent(line), 'end': None, 'parent': None})
    for b in out:
        end = len(lines)
        for j in range(b['start'] + 1, len(lines)):
            if is_code(lines[j]) and indent(lines[j]) <= b['indent']:
                end = j
                break
        while end - 1 > b['start'] and (not lines[end - 1].strip() or is_comment(lines[end - 1])):
            end -= 1
        b['end'] = end
    for b in out:
        best = None
        for p in out:
            if p is not b and p['start'] < b['start'] < p['end'] and p['indent'] < b['indent']:
                if best is None or p['start'] > best['start']:
                    best = p
        b['parent'] = best
    for b in out:
        b['children'] = [c for c in out if c['parent'] is b]
    return out


def load_tree(base):
    files = {}
    for root in ('lmx-dev/kernel-3/kernel', 'lmx-dev/kernel-3/tests', 'tools/lmx_dev'):
        top = os.path.join(base, root)
        for dirpath, _, names in os.walk(top):
            for n in names:
                p = os.path.join(dirpath, n)
                with open(p, 'rb') as f:
                    raw = f.read()
                if b'\0' in raw:
                    continue
                rel = os.path.relpath(p, base).replace(os.sep, '/')
                files[rel] = raw.decode('utf-8', errors='replace').split('\n')
    return files


def pair_index(files):
    idx = collections.defaultdict(list)
    for rel, lines in files.items():
        for i, line in enumerate(lines):
            if '\\' not in line or is_comment(line):
                continue
            for m in PAIR.finditer(line):
                idx[(m.group(1), m.group(2))].append((rel, i))
    return idx


def main():
    base, targets_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(os.path.join(out, 'new'), exist_ok=True)
    files = load_tree(base)
    blocks = {rel: blocks_of(lines) for rel, lines in files.items() if rel.startswith(KERNEL)}
    leaves = [(rel, b) for rel, bl in blocks.items() for b in bl if b['parent'] is not None and not b['children']]
    idx = pair_index(files)
    report = []
    T = {}
    with open(targets_path, encoding='utf-8') as f:
        rows = [line.rstrip('\r\n').split('\t') for line in f][1:]
    for row in rows:
        if len(row) < 4:
            continue
        group, method = row[2], row[3]
        found = [(rel, b) for rel, b in leaves if b['name'] == method and b['parent']['name'] == group]
        if len(found) != 1:
            report.append('NOT REMOVED %s\\%s: %d definitions at base' % (group, method, len(found)))
            continue
        rel, b = found[0]
        T[(rel, b['start'])] = (rel, b)
    kept = []

    # a method can be reached by a name built from text (graph_tool: the literal "real4" is joined to "GraphPut\\put_type_"):
    # a string literal equal to the method's name is a reference to it (a longer message that contains a word is not)
    lit = collections.defaultdict(list)
    strlit = re.compile(r'"((?:[^"\\]|\\.)*)"')
    for rel, lines in files.items():
        for i, line in enumerate(lines):
            if '"' not in line or is_comment(line):
                continue
            for m in strlit.finditer(line):
                lit[m.group(1)].append((rel, i))

    def occurrences(rel, b):
        """the references to a method: the pair `group\\method` outside its block, a call by the short name `method` inside
        its own group (a call among the siblings is written without the group's prefix), and a string literal that names it"""
        pairs = [o for o in idx.get((b['parent']['name'], b['name']), [])
                 if not (o[0] == rel and b['start'] <= o[1] < b['end'])]
        pairs += [o for o in lit.get(b['name'], [])
                  if not (o[0] == rel and b['start'] <= o[1] < b['end']) and o not in pairs]
        bare = []
        if b['parent'] is not None:
            pat = re.compile(r'(?<![A-Za-z0-9_\\])' + re.escape(b['name']) + r'(?![A-Za-z0-9_])')
            lines = files[rel]
            for i in range(b['parent']['start'] + 1, b['parent']['end']):
                if b['start'] <= i < b['end'] or not is_code(lines[i]) or is_comment(lines[i]):
                    continue
                if pat.search(lines[i]):
                    bare.append((rel, i))
        return pairs + [o for o in bare if o not in pairs]

    def inside(o, R):
        for (r2, s2), (_, b2, _) in R.items():
            if r2 == o[0] and s2 <= o[1] < b2['end']:
                return True
        return False

    while True:
        R = {}
        for key, (rel, b) in T.items():
            R[key] = (rel, b, 'target')
        changed = True
        while changed:
            changed = False
            for rel, b in leaves:
                key = (rel, b['start'])
                if key in R:
                    continue
                occ = occurrences(rel, b)
                if occ and all(inside(o, R) for o in occ):
                    R[key] = (rel, b, 'cascade: only called from removed methods, e.g. %s' %
                              ', '.join('%s:%d' % (o[0], o[1] + 1) for o in occ[:3]))
                    changed = True
        blocked = None
        for key, (rel, b) in T.items():
            outside = [o for o in occurrences(rel, b) if not inside(o, R)]
            if outside:
                blocked = (key, rel, b, outside)
                break
        if blocked is None:
            break
        key, rel, b, outside = blocked
        kept.append((rel, b, outside))
        del T[key]
    # groups left empty: every child removed and no code of their own
    removed_groups = {}
    changed = True
    while changed:
        changed = False
        for rel, bl in blocks.items():
            for g in bl:
                key = (rel, g['start'])
                if not g['children'] or key in removed_groups or key in R:
                    continue
                lines = files[rel]
                own = any(is_code(lines[i]) and not any(c['start'] <= i < c['end'] for c in g['children'])
                          for i in range(g['start'] + 1, g['end']))
                gone = all(((rel, c['start']) in R) or ((rel, c['start']) in removed_groups) for c in g['children'])
                if not own and gone:
                    removed_groups[key] = (rel, g, 'group left empty')
                    changed = True
    allrem = {}
    allrem.update(R)
    allrem.update(removed_groups)
    lines_out = {}
    for (rel, s), (_, b, reason) in allrem.items():
        lines_out.setdefault(rel, set())
        start = s
        lines = files[rel]
        while start - 1 >= 0 and is_comment(lines[start - 1]) and indent(lines[start - 1]) >= b['indent']:
            start -= 1
        lines_out[rel].update(range(start, b['end']))
    patch = []
    with open(os.path.join(out, 'removal.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# trial removal over 06613c4ca (helper, 23 December 2026): not applied to main\n')
        for line in report:
            f.write(line + '\n')
        for rel, b, outside in kept:
            f.write('kept\t%s\t%d\t%s\t%s\treferenced outside the removal at %s\n' % (
                rel, b['start'] + 1, b['parent']['name'], b['name'],
                ', '.join('%s:%d' % (o[0], o[1] + 1) for o in outside[:4])))
        for (rel, s), (_, b, reason) in sorted(allrem.items()):
            kind = 'group' if (rel, s) in removed_groups else 'method'
            f.write('%s\t%s\t%d\t%s\t%s\t%s\n' % (kind, rel, s + 1, b['parent']['name'] if b['parent'] else '', b['name'], reason))
        total = 0
        for rel in sorted(lines_out):
            old = files[rel]
            drop = lines_out[rel]
            new = [l for i, l in enumerate(old) if i not in drop]
            total += len(drop)
            path = os.path.join(out, 'new', rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8', newline='\n') as g:
                g.write('\n'.join(new))
            # every line of the diff carries its own newline; the empty element after a final newline is not a line
            old_c = old[:-1] if old and old[-1] == '' else old
            new_c = new[:-1] if new and new[-1] == '' else new
            diff = difflib.unified_diff([l + '\n' for l in old_c], [l + '\n' for l in new_c], 'a/' + rel, 'b/' + rel)
            body = ''.join(diff)
            if body:
                patch.append('diff --git a/%s b/%s\n' % (rel, rel) + body)
        f.write('total lines removed: %d in %d files; methods: %d; groups: %d; kept: %d\n' % (
            total, len(lines_out), len(R), len(removed_groups), len(kept)))
    with open(os.path.join(out, 'removal.patch'), 'w', encoding='utf-8', newline='\n') as p:
        p.write(''.join(patch))
    print('methods removed %d, groups %d, kept %d, lines %d, files %d' % (len(R), len(removed_groups), len(kept), total, len(lines_out)))


if __name__ == '__main__':
    main()
