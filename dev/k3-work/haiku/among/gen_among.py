# gen_among.py (haiku, 24 December 2026): the method among of the group lmx_text_to_int (walk.lm2) reads its list of words at every call. Each call
#   Walk\lmx_text_to_int\among(EXPR "LIST")
# becomes
#   Walk\words_NNN\among(EXPR)
# with one group words_NNN per distinct LIST. The group compares the name with the words of its list under their own lengths: one line per word,
# a word of the same length is one more line (as speed's arena_name_to_int\modifier in speed/words/kernel-3/kernel/modifiers.lm2). The LIST is parsed here,
# at generation, and not at each call. The generic group is removed when no call is left. The same text is compared; a name is 1 exactly when it is one
# of the words, as the old method says.
#   python -I -B gen_among.py <kernel-3 folder read> <kernel-3 folder written> <MAP.tsv>
import glob
import os
import re
import sys

SRC, OUT, MAP = sys.argv[1], sys.argv[2], sys.argv[3]
CALL = 'Walk\\lmx_text_to_int\\among('
BARE = 'lmx_text_to_int\\among('
GROUP_HEAD = '        lmx_text_to_int:'


def skip_literal(text, i, quote):
    # text[i] is the opening quote; the index after the closing quote
    i += 1
    while i < len(text):
        c = text[i]
        if c == '\\':
            i += 2
            continue
        if c == quote:
            return i + 1
        i += 1
    raise ValueError('an unclosed literal at %d' % i)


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
    raise ValueError('no closing parenthesis for the call at %d' % open_idx)


def unescape(s):
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == '\\':
            if i + 1 < len(s) and s[i + 1] == '\\':
                out.append('\\')
                i += 2
                continue
            raise ValueError('an escape other than \\\\ in %r' % s)
        out.append(c)
        i += 1
    return ''.join(out)


def escape(s):
    return s.replace('\\', '\\\\')


def split_call(text, start):
    # start: the index of W of Walk\; returns (index after the call, EXPR, the LIST as written between its quotes)
    open_idx = start + len(CALL) - 1
    close = close_of(text, open_idx)
    stripped = text[open_idx + 1:close].rstrip()
    if not stripped.endswith('"'):
        raise ValueError('the list is not the last argument: %r' % stripped[:80])
    spans = []
    i = 0
    while i < len(stripped):
        c = stripped[i]
        if c in '"\'':
            j = skip_literal(stripped, i, c)
            spans.append((i, j))
            i = j
            continue
        i += 1
    if not spans or spans[-1][1] != len(stripped) or stripped[spans[-1][0]] != '"':
        raise ValueError('the last argument is not a string: %r' % stripped[:80])
    s0, s1 = spans[-1]
    expr = stripped[:s0].rstrip()
    if not expr:
        raise ValueError('no expression before the list')
    return close + 1, expr, stripped[s0 + 1:s1 - 1]


def words_of(content):
    words = []
    for w in unescape(content).split(' '):
        if w == '':
            raise ValueError('an empty word in %r' % content)
        if w not in words:
            words.append(w)
    return words


def group_text(n, content, nl):
    lines = [
        '        words_%03d:' % n,
        '            name :@KernelLmx',
        '            return: int',
        '            # the words of "%s": one line per word under its length; a word of the same length is one more line' % content,
        '            among:',
        '                if: name = 0',
        '                    return: 0',
        '                count :size_t length(name)',
        '                bytes :@char (cast: (@char) name\\storage)',
    ]
    for w in words_of(content):
        lines.append('                if: count = %dU && Memory\\left_right_count\\compare(bytes "%s" count) = 0' % (len(w), escape(w)))
        lines.append('                    return: 1')
    lines.append('                return: 0')
    lines.append('        ---')
    return ''.join(x + nl for x in lines)


def replace_group(text, nl, groups):
    lines = text.splitlines(keepends=True)
    head = [i for i, l in enumerate(lines) if l.rstrip('\r\n') == GROUP_HEAD]
    if len(head) != 1:
        raise ValueError('the group head is found %d times' % len(head))
    head = head[0]
    end = None
    for j in range(head + 1, len(lines)):
        if lines[j].rstrip('\r\n') == '        ---':
            end = j
            break
    if end is None:
        raise ValueError('the group has no end')
    # the group holds the among method and nothing else
    for l in lines[head + 1:end]:
        s = l.rstrip('\r\n')
        if re.match(r'^            [A-Za-z_]+:$', s) and s.strip() != 'among:':
            raise ValueError('the group holds another method: %r' % s)
    new = ''.join(group_text(n, content, nl) for n, content in groups)
    return ''.join(lines[:head]) + new + ''.join(lines[end + 1:])


files = sorted(glob.glob(os.path.join(SRC, 'kernel', '*.lm2'))) + sorted(glob.glob(os.path.join(SRC, 'tests', '*.lm2')))
lists = []
index = {}
calls = []
changed = {}
for path in files:
    with open(path, encoding='utf-8', newline='') as f:
        text = f.read()
    if BARE not in text:
        continue
    rel = os.path.relpath(path, SRC).replace('\\', '/')
    nl = '\r\n' if '\r\n' in text else '\n'
    out = []
    pos = 0
    for occ in [m.start() for m in re.finditer(re.escape(BARE), text)]:
        start = occ - len('Walk\\')
        if start < pos or text[start:occ] != 'Walk\\':
            raise ValueError('a call without Walk\\ in %s at %d' % (rel, occ))
        end, expr, content = split_call(text, start)
        if content not in index:
            lists.append(content)
            index[content] = len(lists)
        n = index[content]
        calls.append((rel, text.count('\n', 0, start) + 1, content, n))
        out.append(text[pos:start])
        out.append('Walk\\words_%03d\\among(%s)' % (n, expr))
        pos = end
    out.append(text[pos:])
    changed[rel] = (''.join(out), nl)

if 'kernel/walk.lm2' not in changed:
    raise ValueError('walk.lm2 holds the group and must change')
groups = [(i + 1, c) for i, c in enumerate(lists)]
for rel, (text, nl) in list(changed.items()):
    if rel == 'kernel/walk.lm2':
        text = replace_group(text, nl, groups)
    if BARE in text:
        raise ValueError('a call of the generic method is left in %s' % rel)
    dest = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    print('wrote %s (%d lines)' % (rel, text.count('\n')))

counts = {}
for rel, line, content, n in calls:
    counts[n] = counts.get(n, 0) + 1
with open(MAP, 'w', encoding='utf-8', newline='\n') as f:
    f.write('group\tcalls\twords\tlist (as written between the quotes)\n')
    for n, content in groups:
        f.write('words_%03d\t%d\t%d\t%s\n' % (n, counts.get(n, 0), len(words_of(content)), content))
with open(MAP + '.calls', 'w', encoding='utf-8', newline='\n') as f:
    f.write('file\tline\tgroup\n')
    for rel, line, content, n in calls:
        f.write('%s\t%d\twords_%03d\n' % (rel, line, n))
print('calls: %d in %d files; distinct lists: %d; words in all lists: %d' % (len(calls), len(changed), len(lists), sum(len(words_of(c)) for c in lists)))
