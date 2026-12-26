# The bytes of a quoted name in C, ONE rule for every writer (mac, 26 December 2026; opus: `ident` of l1_text still wrote the raw bytes after lmq_x, so
# "`a b`" came out lmq_xa b): `L1Text words name_piece` says how byte `at` is written, the three emitters' `name_bytes` and `ident` call it. The test of
# l1_text asks the new answer. apply_ident.py KERNELFOLDER, after quoted/apply.py
import os, sys
folder = sys.argv[1]
def edit(rel, old, new, count=1):
    p = os.path.join(folder, rel)
    s = open(p, encoding='utf-8', newline='').read()
    assert s.count(old) == count, (rel, s.count(old), count, old[:120])
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))

edit('l1_text.lm2', '''            # the two hex digits of a byte, in one text of all of them''', '''            # THE C SPELLING OF BYTE at OF A QUOTED NAME, the one rule of every writer of C: the byte itself where the name is one C identifier, else its two
            # hex digits (quoted_prefix puts lmq_x before them); piece_size takes its length
            name_piece:
                bytes :@char
                count :size_t
                at :size_t
                piece_size :@size_t
                return: @char
                of:
                    if: L1Text\\words\\identifier\\name(bytes count) != 0
                        piece_size@ := 1U
                        return: bytes + at
                    piece_size@ := 2U
                    return: L1Text\\words\\hex_pair\\of((cast: (int) (cast: (uchar) bytes[at])))
            ---
            # the two hex digits of a byte, in one text of all of them''')
edit('l1_text.lm2', '''                        return: bytes\\add(name + 1U inner)
''', '''                        at :size_t 0U
                        while: at < inner
                            piece_size :size_t 0U
                            piece :@char L1Text\\words\\name_piece\\of(name + 1U, inner, at, @piece_size)
                            if: bytes\\add(piece piece_size) != 0
                                return: 1
                            at := at + 1U
                        return: 0
''')
for f in ('l1_emit_decl.lm2', 'l1_emit_expr.lm2', 'l1_emit_stmt.lm2'):
    p = os.path.join(folder, f)
    lines = open(p, encoding='utf-8', newline='').read().split('\n')
    at = next(k for k, t in enumerate(lines) if t.strip() == 'name_bytes:')
    add = next(k for k in range(at, at + 8) if lines[k].strip() == 'add:')
    end = next(k for k in range(add, add + 14) if lines[k].strip() == 'return: 0')
    pad = lines[add][:len(lines[add]) - len(lines[add].lstrip())] + '    '
    body = ['i :size_t 0U', 'while: i < size', '    piece_size :size_t 0U', '    piece :@char L1Text\\words\\name_piece\\of(text size i @piece_size)',
            '    if: bytes\\add(piece piece_size) != 0', '        return: 1', '    i := i + 1U', 'return: 0']
    lines[add + 1:end + 1] = [pad + t for t in body]
    open(p, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
tests = os.path.join(os.path.dirname(os.path.abspath(folder)), 'tests')
p = os.path.join(tests, 'l1_text.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''            if: L1Text\\sink\\ident_job(data := "`a b`", count := 5U) != 0
                return: 17
'''
new = '''            # a name that is no C identifier is lmq_x and two hex digits of every byte
            spaced :@char L1Text\\sink\\ident_job(data := "`a b`", count := 5U)
            if: spaced = 0 || Memory\\left_right_count\\compare(spaced "lmq_x612062" 11U) != 0 || Memory\\text\\measure(spaced) != 11U
                return: 17
'''
assert s.count(old) == 1, s.count(old)
s = s.replace(old, new).replace('one that is no C identifier has none and is refused', 'one that is no C identifier is lmq_x and its bytes in hex')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('one rule of the bytes of a quoted name; the test asks lmq_x612062')
