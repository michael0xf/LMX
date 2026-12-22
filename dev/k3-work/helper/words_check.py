# For every record the Reader answers "not written yet" (code 99), compare the words and numbers of its expected tree with the words and
# numbers of its source, in their order. Nothing of the kernel: the references and the sources of origin/main, read by git.
import re, subprocess, sys
X = 'origin/main'
def show(path):
    return subprocess.run(['git', 'show', X + ':' + path], capture_output=True).stdout
def unescape(b):
    out = bytearray(); i = 0
    while i < len(b):
        if b[i] == 0x5c and i + 1 < len(b):
            c = b[i + 1]
            out += {0x5c: b'\\', 0x72: b'\r', 0x30: b'\0', 0x73: b' ', 0x74: b'\t'}.get(c, bytes([c])) if c in (0x5c, 0x72, 0x30, 0x73, 0x74) else bytes([c])
            i += 2
        else:
            out.append(b[i]); i += 1
    return bytes(out).decode('utf-8', 'replace')
TOK = re.compile(r'[A-Za-z_][A-Za-z0-9_]*|\d+(?:\.\d+)?(?:[eE][+-]?\d+)?')
def source_tokens(text):
    # a backslash at a line end splices the line into the next one (the text is one piece)
    text = re.sub(r'\\\n', '', text)
    return TOK.findall(text)
def tree_tokens(expected):
    # the heads and the atoms in the order of the tree; a head may run over two lines (a name in backticks)
    toks = []
    for m in re.finditer(r'frame head="([^"]*)" body=|^\s*atom "([^\n]*)"$', expected, re.M):
        if m.group(1) is not None:
            if m.group(1).startswith('var[]'):
                continue
            toks += TOK.findall(m.group(1))
        else:
            toks += TOK.findall(m.group(2))
    return toks
def place_ok(src, expected):
    first = expected.split(chr(10))[0]
    m = re.match(r'REFUSED (\d+) (\d+):(\d+)', first)
    if not m:
        return first + ' | place not read'
    line, col = int(m.group(2)), int(m.group(3))
    lines = src.split(chr(10))
    if line < 1 or line > len(lines):
        return first + ' | the line is outside the source'
    if col < 1 or col > len(lines[line - 1]) + 1:
        return first + ' | the column is outside the line'
    return first + ' | inside the source, at ' + repr(lines[line - 1][col - 1:col + 6])

def load_lines(path):
    return open(path, encoding='utf-8', errors='replace').read().split('\n')
# usage: python words_check.py <output of reader_check with its show copy> <own reference file>; set and stream are read from origin/main
RC = sys.argv[1] if len(sys.argv) > 1 else 'dev/k3-work/helper/run/rc-m103.out'
OWN = sys.argv[2] if len(sys.argv) > 2 else 'dev/k3-work/helper/run/cand-own12.txt'
rc = load_lines(RC)
set99 = [int(l.split()[-1]) for l in rc if l.startswith('  not yet written, record ')]
# the stream's lines come before the first own case: the own cases print their own ordinal with the same words
first_own = next((i for i, l in enumerate(rc) if l.startswith('own case at byte')), len(rc))
stream99 = [int(l.split()[-1]) for l in rc[:first_own] if l.startswith('  not yet written, stream record ')]
# the own records answered 99: the block that starts at 'own case at byte N' is the record that starts at byte N of the own file
own_bytes = open(OWN, 'rb').read()
offs = {}
pos = 0
while pos < len(own_bytes):
    nl = own_bytes.index(b'\n', pos); hh = own_bytes[pos:nl].split(); sbb, tbb = int(hh[2]), int(hh[3])
    offs[pos] = hh[1].decode(); pos = nl + 1 + sbb + tbb
own99 = []
starts = [i for i, l in enumerate(rc) if l.startswith('own case at byte')]
for j, s in enumerate(starts):
    e = starts[j + 1] if j + 1 < len(starts) else len(rc)
    if any(x.startswith('form not written yet') for x in rc[s:e]):
        own99.append(offs.get(int(rc[s].split()[-1]), '?'))
report = []
fit = []; nofit = []; refusals = []
# the set: the path is the source, the expected follows it at once
body = show('lmx-dev/kernel-3/tests/parser-set-reference.txt')
pos = 0
while pos < len(body):
    nl = body.index(b'\n', pos); h = body[pos:nl].split(); n = int(h[1]); pb, eb = int(h[2]), int(h[3]); st = nl + 1
    path = body[st:st+pb].decode('utf-8', 'replace'); expected = body[st+pb:st+pb+eb].decode('utf-8', 'replace')
    pos = st + pb + eb
    if n not in set99: continue
    src = show(path).decode('utf-8', 'replace')
    if expected.startswith('REFUSED'):
        refusals.append(('set %d' % n, path, place_ok(src, expected))); continue
    a = source_tokens(src); b = tree_tokens(expected)
    (fit if a == b else nofit).append(('set %d' % n, path, a, b))
# the stream: the title, the source (escaped) and the tree, in order; the ordinal counts from 0
body = show('lmx-dev/kernel-3/tests/parser-stream-reference.txt')
pos = 0; ordinal = 0
while pos < len(body):
    nl = body.index(b'\n', pos); h = body[pos:nl].split(); sb, tb = int(h[2]), int(h[3]); st = nl + 1
    title = h[1].decode(); src = unescape(body[st:st+sb]); expected = body[st+sb:st+sb+tb].decode('utf-8', 'replace')
    pos = st + sb + tb
    if ordinal in stream99:
        if expected.startswith('REFUSED'):
            refusals.append(('stream %d %s' % (ordinal, title), '', place_ok(src, expected))); ordinal += 1; continue
        a = source_tokens(src); b = tree_tokens(expected)
        (fit if a == b else nofit).append(('stream %d %s' % (ordinal, title), '', a, b))
    ordinal += 1
# the own: the same layout, the name is the record's name
body = open(OWN, 'rb').read()
pos = 0
while pos < len(body):
    nl = body.index(b'\n', pos); h = body[pos:nl].split(); sb, tb = int(h[2]), int(h[3]); st = nl + 1
    name = h[1].decode(); src = unescape(body[st:st+sb]); expected = body[st+sb:st+sb+tb].decode('utf-8', 'replace')
    pos = st + sb + tb
    if name in own99:
        if expected.startswith('REFUSED'):
            refusals.append(('own ' + name, '', place_ok(src, expected))); continue
        a = source_tokens(src); b = tree_tokens(expected)
        (fit if a == b else nofit).append(('own ' + name, '', a, b))
print('not written: set %d, stream %d, own %d' % (len(set99), len(stream99), len(own99)))
print('fit: %d, do not fit: %d, refusals (not a tree): %d' % (len(fit), len(nofit), len(refusals)))
for name, path, first in refusals: print('REFUSAL', name, '|', first)
for name, path, a, b in nofit:
    print('DO NOT FIT', name, path)
    print('   source :', a)
    print('   tree   :', b)
open('dev/k3-work/helper/run/words-check.txt', 'w', encoding='utf-8').write(
    '\n'.join(['fit: %d, do not fit: %d, refusals: %d' % (len(fit), len(nofit), len(refusals))] + ['FIT ' + n for n, p, a, b in fit] +
              [('DO NOT FIT %s %s\n   source : %s\n   tree   : %s' % (n, p, a, b)) for n, p, a, b in nofit]) + '\n')
