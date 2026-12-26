# A name in backquotes that is no C identifier is written into the C, not refused (mac, 26 December 2026; opus: a name of the language is a name of the language,
# the C gets a spelling of its own, one rule for every place a name goes into C; the text and the graph keep the name). The spelling: lmq_x and two hex digits
# of every byte of the name. No other name has it: a plain name that begins lmq_ takes lmq_ before it, a quoted name that is a C identifier is lmq_q or lmw_.
# apply.py KERNELFOLDER
import os, re, sys
folder = sys.argv[1]
files = {}
def get(f):
    if f not in files:
        files[f] = open(os.path.join(folder, f + '.lm2'), encoding='utf-8', newline='').read()
    return files[f]
def sub(f, old, new, count=1):
    s = get(f)
    assert s.count(old) == count, (f, s.count(old), count, old[:120])
    files[f] = s.replace(old, new)

pairs = ''.join('%02x' % i for i in range(256))
sub('l1_text', '''                    if: L1Text\\words\\identifier\\name(bytes count) != 0
                        return: "lmq_q"
                    return: 0
            ---
''', '''                    if: L1Text\\words\\identifier\\name(bytes count) != 0
                        return: "lmq_q"
                    return: "lmq_x"
            ---
            # the two hex digits of a byte, in one text of all of them: a quoted name that is no C identifier is written with these after lmq_x
            hex_pair:
                value :int
                return: @char
                of:
                    pairs :@char "%s"
                    return: pairs + value * 2
            ---
''' % pairs)
s = get('l1_text')
lines = s.split('\n')
# the comment over quoted_prefix said such a name is refused
at = next(k for k, t in enumerate(lines) if "lmq_); a quoted name that is no C identifier has no trace" in t)
lines[at] = lines[at].split('lmq_); a quoted name')[0] + 'lmq_); a quoted name that is no C identifier is lmq_x and the hex digits of its bytes (hex_pair)'
files['l1_text'] = '\n'.join(lines)

# each writer of C has its own `bytes`: beside it, the bytes of a quoted name
def writer(f):
    s = get(f)
    m = re.search(r'\n( +)bytes:\n(?:\1 .*\n)+?\1---\n', s)
    assert m, f
    pad = m.group(1)
    body = '''# the bytes of a quoted name: as they are where they are one C identifier, else two hex digits of every byte (after lmq_x, quoted_prefix)
name_bytes:
    text :@char
    size :size_t
    return: int
    add:
        if: L1Text\\words\\identifier\\name(text size) != 0
            return: bytes\\add(text size)
        i :size_t 0U
        while: i < size
            if: bytes\\add(L1Text\\words\\hex_pair\\of((cast: (int) (cast: (uchar) text[i]))) 2U) != 0
                return: 1
            i := i + 1U
        return: 0
---
'''
    body = ''.join(pad + t + '\n' if t else '\n' for t in body.split('\n')[:-1])
    files[f] = s[:m.end()] + body + s[m.end():]

# at every place: the refusal of a name with no trace goes (there is none now), the bytes go through name_bytes
def site(f, prefix_var, name_text):
    lines = get(f).split('\n')
    at = [k for k, t in enumerate(lines) if re.search(r'\b%s :@char L1Text\\words\\quoted_prefix\\of\(%s, ' % (prefix_var, re.escape(name_text)), t)]
    assert at, (f, prefix_var)
    for k in reversed(at):
        assert lines[k + 1].strip() == 'if: %s = 0' % prefix_var and 'refusal\\refuse(rule\\quoted()' in lines[k + 2], (f, k, lines[k + 1])
        del lines[k + 1:k + 3]
        j = k + 1
        while 'bytes\\add(%s ' % name_text not in lines[j]:
            j += 1
            assert j < k + 6, (f, k, 'no bytes of the name')
        lines[j] = lines[j].replace('bytes\\add(%s ' % name_text, 'name_bytes\\add(%s ' % name_text)
    files[f] = '\n'.join(lines)
    return len(at)

done = 0
for f in ('l1_emit_decl', 'l1_emit_expr', 'l1_emit_stmt'):
    writer(f)
done += site('l1_emit_decl', 'prefix', 'name + 1U')
done += site('l1_emit_expr', 'prefix', 'word_text + 1U')
done += site('l1_emit_expr', 'callee_quoted', 'chars + 1U')
done += site('l1_emit_expr', 'amp_prefix', 'chars + amp_start')
done += site('l1_emit_expr', 'index_prefix', 'chars + base_start')
done += site('l1_emit_expr', 'record_quoted', 'base_text + 1U')
done += site('l1_emit_stmt', 'head_quoted', 'head_text + 1U')
assert done == 8, done
# the refusal itself is written nowhere now
for f in ('l1_emit_decl', 'l1_emit_expr', 'l1_emit_stmt'):
    s, n = re.subn(r'\n( +)quoted:\n +return: "a quoted name that is no C identifier is not written yet"\n\1---(?=\n)', '', get(f))
    assert n == 1 or 'rule\\quoted' not in s, (f, n)
    assert 'rule\\quoted' not in s, f
    files[f] = s
# a text in a constant table (the path of a method in its row): a byte of UTF-8 is no control byte, though `char` is signed
sub('l1_unit', '''                                        if: letters[j] < 32
''', '''                                        if: (cast: (uchar) letters[j]) < 32
''')
for f, s in files.items():
    open(os.path.join(folder, f + '.lm2'), 'w', encoding='utf-8', newline='').write(s)
print('places', done, 'files', sorted(files))
