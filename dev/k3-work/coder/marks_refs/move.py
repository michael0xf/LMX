# The references of the five tests of the emitter's text moved to the marked text, with the proof: every new text with its mark
# lines taken out is the old one byte for byte; whatever is not stops the script.
#   python move.py <tests of main> <folder with the runs' outputs <case>.out> <out folder of the new tests> <proof file>
import sys, re, hashlib
src, runs, out, proof = sys.argv[1:5]
MARK = re.compile(rb'^/\*@ [^\n]*\*/\n', re.M)
ESC = {b'n': b'\n', b't': b'\t', b'"': b'"', b'\\': b'\\', b"'": b"'"}


def strip(b):
    return MARK.sub(b'', b)


def decode(lit):
    return re.sub(rb'\\([0-7]{1,3}|.)', lambda m: bytes([int(m.group(1), 8)]) if m.group(1)[:1] in b'01234567' else ESC[m.group(1)], lit, flags=re.S)


def encode(b):
    b = b.replace(b'\\', b'\\\\').replace(b'"', b'\\"').replace(b'\n', b'\\n').replace(b'\t', b'\\t')
    return re.sub(rb'[\x00-\x1f]', lambda m: b'\\%03o' % m.group(0)[0], b)


def spliced(lit, new):
    # the old literal as it is written, with the mark lines of the new text put in between its bytes
    units = [m.group(0) for m in re.finditer(rb'\\(?:[0-7]{1,3}|.)|.', lit, re.S)]
    at, out = 0, []
    for mm in list(MARK.finditer(new)) + [None]:
        stop = mm.start() if mm else len(new)
        take = stop - at
        out.extend(units[:take])
        units = units[take:]
        if mm:
            out.append(encode(mm.group(0)))
            at = mm.end()
    assert not units
    return b''.join(out)


def read(p):
    return open(p, 'rb').read().replace(b'\r\n', b'\n')


def dumps(case):
    return re.findall(rb'<<<ACTUAL\n(.*?)\n>>>ACTUAL\n', read('%s/%s.out' % (runs, case)), re.S)


lines = []


def say(case, what, old, new):
    assert strip(new) == old, ('NOT THE OLD TEXT', case, what)
    lines.append('%s\t%s\told %d bytes sha256 %s\tnew %d bytes\t%d mark lines\tnew without them = old' % (
        case, what, len(old), hashlib.sha256(old).hexdigest()[:16], len(new), len(MARK.findall(new))))


def moved(found, old):
    hits = sorted(set(d for d in found if strip(d) == old))
    assert len(hits) == 1, ('not one actual text for', old[:80], len(hits))
    return hits[0]


for case in ('l1_emit_fn', 'l1_emit_header', 'l1_receivers', 'l1_unit'):
    s = read('%s/%s.lm2' % (src, case))
    found = dumps(case)
    wanted = [d for d in found]
    n = [0]

    def one(m):
        old = decode(m.group(2))
        if not any(strip(d) == old and d != old for d in found):
            return m.group(0)
        new = moved(found, old)
        n[0] += 1
        say(case, 'line %d' % (s[:m.start()].count(b'\n') + 1), old, new)
        lit = spliced(m.group(2), new)
        assert decode(lit) == new, ('the literal does not read back', m.group(2)[:80])
        return m.group(1) + lit + m.group(3)

    s2 = re.sub(rb'(same\\run\([A-Za-z_0-9]+ ")((?:[^"\\]|\\.)*)("\))', one, s)
    if n[0]:
        open('%s/%s.lm2' % (out, case), 'wb').write(s2)
    if case == 'l1_emit_header':
        old = read('%s/header-p0-expected.txt' % src)
        new = moved(found, old)
        say(case, 'header-p0-expected.txt', old, new)
        open('%s/header-p0-expected.txt' % out, 'wb').write(new)

# forms: the expected text of a case is a part of the unit, and the case's header counts its bytes
ref = read('%s/forms-reference.txt' % src)
log = read('%s/forms.out' % runs)
failed = re.findall(rb'the C written does not contain the expected text:\n(.*?)\nfailed case:\n([a-z_0-9]+)\n', log, re.S)
assert failed
for unit, name in failed:
    head = re.search(rb'== ' + name + rb' (\d+) (\d+) (\d+)\n', ref)
    d, m_, e = [int(x) for x in head.groups()]
    start = head.end() + d + m_
    old = ref[start:start + e]
    bare = strip(unit)
    assert bare.count(old) == 1, ('the old text is not once in the unit', name, bare.count(old))
    at = bare.index(old)
    # places of the bare text back in the marked one
    where, i = [], 0
    for mm in list(MARK.finditer(unit)) + [None]:
        stop = mm.start() if mm else len(unit)
        where.extend(range(i, stop))
        if mm:
            i = mm.end()
    new = unit[where[at]:where[at + len(old) - 1] + 1]
    say('forms', name.decode(), old, new)
    ref = ref[:head.start()] + b'== %s %d %d %d\n' % (name, d, m_, len(new)) + ref[head.end():start] + new + ref[start + e:]
open('%s/forms-reference.txt' % out, 'wb').write(ref)
open(proof, 'wb').write(('\n'.join(lines) + '\n').encode('utf-8'))
print(len(lines), 'texts moved, each the old one once its mark lines are taken out')
