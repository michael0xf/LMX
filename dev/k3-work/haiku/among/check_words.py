# check_words.py (haiku, 24 December 2026): checks the output of gen_among.py. Read only.
#   python -I -B check_words.py <kernel-3 folder read (the snapshot)> <kernel-3 folder written> <MAP.tsv>
# 1. Reverse: every words_NNN call goes back to Walk\lmx_text_to_int\among(EXPR "LIST") with the list of the map, and the group block of walk.lm2 back to
#    the original block; the result is the original file, byte for byte (so nothing else changed).
# 2. The words of each generated group, parsed from the lines it holds, are the words of its list; each line's length is the length of its word.
# 3. Semantics: the old method (the loop over the list text) and the generated group give the same answer on every name tried: the words of all
#    lists, their parts, random strings over an alphabet that includes space, backslash and parentheses, and the empty name.
import glob
import os
import random
import re
import sys

SRC, OUT, MAP = sys.argv[1], sys.argv[2], sys.argv[3]
GROUP_HEAD = '        lmx_text_to_int:'
GEN_LINE = re.compile(r'^                if: count = (\d+)U && Memory\\left_right_count\\compare\(bytes "(.*?)" count\) = 0$')
CALL = re.compile(r'Walk\\words_(\d{3})\\among\(')


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def skip_literal(text, i, quote):
    i += 1
    while i < len(text):
        c = text[i]
        if c == '\\':
            i += 2
            continue
        if c == quote:
            return i + 1
        i += 1
    raise ValueError('an unclosed literal')


def close_of(text, open_idx):
    depth = 0
    i = open_idx
    while i < len(text):
        c = text[i]
        if c in '"\'':
            i = skip_literal(text, i, c)
            continue
        if c == '(':
            depth += 1
        elif c == ')':
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError('no closing parenthesis')


def unescape(s):
    out, i = [], 0
    while i < len(s):
        if s[i] == '\\':
            if i + 1 < len(s) and s[i + 1] == '\\':
                out.append('\\')
                i += 2
                continue
            raise ValueError('an escape other than \\\\ in %r' % s)
        out.append(s[i])
        i += 1
    return ''.join(out)


def words_of(content):
    words = []
    for w in unescape(content).split(' '):
        if w == '':
            raise ValueError('an empty word')
        if w not in words:
            words.append(w)
    return words


def old_among(name, text):
    # the method as it is in the snapshot: the loop over the words of text
    if name is None:
        return 0
    at = 0
    while at < len(text):
        stop = at
        while stop < len(text) and text[stop] != ' ':
            stop += 1
        if stop - at == len(name) and text[at:stop] == name:
            return 1
        at = stop
        if at < len(text) and text[at] == ' ':
            at += 1
    return 0


def new_among(name, pairs):
    # the generated method: the length chooses the line, the line compares the bytes
    if name is None:
        return 0
    for n, w in pairs:
        if len(name) == n and name == w:
            return 1
    return 0


problems = []

# the map: group -> list as written
groups_map = {}
for line in read(MAP).split('\n')[1:]:
    if not line:
        continue
    group, calls, nwords, content = line.split('\t', 3)
    groups_map[group] = (int(calls), int(nwords), content)
print('map: %d groups, %d calls' % (len(groups_map), sum(v[0] for v in groups_map.values())))

# 2. the generated lines of each group
out_walk = read(os.path.join(OUT, 'kernel', 'walk.lm2'))
lines = out_walk.split('\r\n') if '\r\n' in out_walk else out_walk.split('\n')
pairs_of = {}
current = None
for line in lines:
    m = re.match(r'^        (words_\d{3}):$', line)
    if m:
        current = m.group(1)
        pairs_of[current] = []
        continue
    if current and line == '        ---':
        current = None
        continue
    if current:
        g = GEN_LINE.match(line)
        if g:
            n, lit = int(g.group(1)), unescape(g.group(2))
            if len(lit) != n:
                problems.append('%s: a line says %d for the word %r' % (current, n, lit))
            pairs_of[current].append((n, lit))
if sorted(pairs_of) != sorted(groups_map):
    problems.append('groups in the file %d, in the map %d' % (len(pairs_of), len(groups_map)))
for g, (calls, nwords, content) in groups_map.items():
    parsed = [w for _, w in pairs_of.get(g, [])]
    if parsed != words_of(content) or len(parsed) != nwords:
        problems.append('%s: the lines hold %r, the list is %r' % (g, parsed[:5], words_of(content)[:5]))
print('groups parsed: %d; lines: %d' % (len(pairs_of), sum(len(v) for v in pairs_of.values())))

# 1. reverse to the snapshot, byte for byte
src_files = sorted(glob.glob(os.path.join(SRC, 'kernel', '*.lm2'))) + sorted(glob.glob(os.path.join(SRC, 'tests', '*.lm2')))
checked = 0
for path in src_files:
    rel = os.path.relpath(path, SRC).replace('\\', '/')
    dest = os.path.join(OUT, rel)
    if not os.path.exists(dest):
        continue
    orig, text = read(path), read(dest)
    back, pos = [], 0
    for m in CALL.finditer(text):
        start = m.start()
        if start < pos:
            continue
        n = m.group(1)
        open_idx = m.end() - 1
        close = close_of(text, open_idx)
        expr = text[open_idx + 1:close]
        back.append(text[pos:start])
        back.append('Walk\\lmx_text_to_int\\among(%s "%s")' % (expr, groups_map['words_' + n][2]))
        pos = close + 1
        checked += 1
    back.append(text[pos:])
    back = ''.join(back)
    if rel == 'kernel/walk.lm2':
        orig_head = orig.index(GROUP_HEAD)
        orig_end = orig.index('\n        ---', orig_head) + len('\n        ---')
        orig_block = orig[orig_head:orig_end]
        first = back.index('        words_001:')
        last = back.index('        ---', back.index('        words_100:')) + len('        ---')
        back = back[:first] + orig_block + back[last:]
    if back != orig:
        # the first differing place
        k = next((i for i in range(min(len(back), len(orig))) if back[i] != orig[i]), min(len(back), len(orig)))
        problems.append('%s: not the snapshot after the reverse; first difference at %d: %r | %r' % (rel, k, back[k:k + 60], orig[k:k + 60]))
    else:
        print('reverse ok: %s' % rel)
print('calls reversed: %d' % checked)

# 3. the same answers
alphabet = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 \\()[]{}:=+-*/<>!&|.;,"\'_'
rnd = random.Random(20261224)
all_words = set()
for g, (calls, nwords, content) in groups_map.items():
    all_words.update(words_of(content))
names = set([''])
for w in all_words:
    names.add(w)
    for k in range(1, len(w)):
        names.add(w[:k])
        names.add(w[k:])
for _ in range(3000):
    names.add(''.join(rnd.choice(alphabet) for _ in range(rnd.randint(1, 8))))
names = sorted(names)
differ = 0
tested = 0
for g, (calls, nwords, content) in groups_map.items():
    text = unescape(content)
    pairs = pairs_of.get(g, [])
    for name in names:
        tested += 1
        if old_among(name, text) != new_among(name, pairs):
            differ += 1
            if differ <= 5:
                problems.append('%s: %r gives %d old and %d new' % (g, name, old_among(name, text), new_among(name, pairs)))
print('semantics: %d names x %d groups = %d answers; differ: %d' % (len(names), len(groups_map), tested, differ))

print('problems: %d' % len(problems))
for p in problems[:40]:
    print('  ' + p)
