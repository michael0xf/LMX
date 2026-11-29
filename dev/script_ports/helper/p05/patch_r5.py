import io
BS = chr(92)
NL = chr(10)
Q = chr(34)

def edit(path, pairs):
    t = io.open(path, encoding='utf-8', newline='').read()
    lines = t.split(NL)
    for old, new in pairs:
        hits = [i for i, l in enumerate(lines) if l == old]
        assert len(hits) == 1, (path.rsplit(chr(92), 1)[1], repr(old[:60]), len(hits))
        lines[hits[0]] = new
        print('  ok line', hits[0] + 1)
    io.open(path, 'w', encoding='utf-8', newline='').write(NL.join(lines))

def block(path, old_block, new_block):
    t = io.open(path, encoding='utf-8', newline='').read()
    assert t.count(old_block) == 1, (path.rsplit(chr(92), 1)[1], t.count(old_block))
    t = t.replace(old_block, new_block)
    io.open(path, 'w', encoding='utf-8', newline='').write(t)
    print('  ok block')

PART = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\part\register_examples_common.lm2'
P05 = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\register_operator_depth_examples.lm2'
P09 = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\register_expression_slices_examples.lm2'

print('PART: quote branch emits backslash+quote')
edit(PART, [
    ('            if: rs_buf_str(out, len, cap, "' + BS + Q + '") != 0',
     '            if: rs_buf_str(out, len, cap, "' + BS*3 + Q + '") != 0'),
])

print('PART: compare_or_write signature')
edit(PART, [
    ('fn: rs_compare_or_write (char@: path; char@: content; size_t: content_len; int: check_flag; char@@: changed; size_t@: changed_n; char@: rel; char@: prog) int',
     'fn: rs_compare_or_write (char@: path; char@: content; size_t: content_len; int: check_flag; char@@: changed; size_t@: changed_n; size_t@: changed_lens; char@: rel; size_t: rel_len; char@: prog) int'),
])

print('PART: length-carrying changed entry')
block(PART,
    '    changed[changed_n[0]] := txt_dup(rel)' + NL + '    changed_n[0] := changed_n[0] + 1U',
    '    char@: rdup c.malloc(rel_len + 1U)' + NL +
    '    if: rdup = 0' + NL +
    '        return: 1' + NL +
    '    ---' + NL +
    '    c.memcpy(rdup, rel, rel_len)' + NL +
    '    rdup[rel_len] := (cast: (char) 0)' + NL +
    '    changed[changed_n[0]] := rdup' + NL +
    '    changed_lens[changed_n[0]] := rel_len' + NL +
    '    changed_n[0] := changed_n[0] + 1U')

print('P05: names drop trailing separators')
block(P05,
    '        size_t: sl dlen' + NL +
    '        size_t: lastp 0U' + NL +
    '        size_t: k 0U' + NL +
    '        while: k < sl' + NL +
    '            if: dec[k] = 47 || dec[k] = 92' + NL +
    '                lastp := k + 1U' + NL +
    '            ---' + NL +
    '            k := k + 1U' + NL +
    '        ---' + NL +
    '        names[i] := txt_dup(dec + lastp)',
    '        size_t: sl dlen' + NL +
    '        size_t: nl dlen' + NL +
    '        size_t: lastp 0U' + NL +
    '        size_t: k 0U' + NL +
    '        int: stripping 1' + NL +
    '        while: stripping != 0' + NL +
    '            stripping := 0' + NL +
    '            if: nl > 0U' + NL +
    '                if: dec[nl - 1U] = 47 || dec[nl - 1U] = 92' + NL +
    '                    nl := nl - 1U' + NL +
    '                    stripping := 1' + NL +
    '                ---' + NL +
    '            ---' + NL +
    '        ---' + NL +
    '        while: k < nl' + NL +
    '            if: dec[k] = 47 || dec[k] = 92' + NL +
    '                lastp := k + 1U' + NL +
    '            ---' + NL +
    '            k := k + 1U' + NL +
    '        ---' + NL +
    '        names[i] := txt_dup(dec + lastp)')

print('P05: changed_lens array')
block(P05,
    '    char@@: changed c.calloc(24U, sizeof(char@))' + NL + '    size_t: changed_n 0U',
    '    char@@: changed c.calloc(24U, sizeof(char@))' + NL +
    '    size_t: changed_n 0U' + NL +
    '    size_t@: changed_lens c.calloc(24U, sizeof(size_t))')

print('P05: write-mode NUL-id refusal')
block(P05,
    '    ---' + NL +
    '    i := 0U' + NL +
    '    while: i < count' + NL +
    '        int: later 0',
    '    ---' + NL +
    '    i := 0U' + NL +
    '    while: i < count' + NL +
    '        if: check_flag = 0 && c.memchr(ids[i], 0, id_lens[i]) != 0' + NL +
    '            c.fprintf(c.stderr, "%s: error: an id contains NUL' + BS + 'n", prog)'.replace(BS + 'n", prog)', BS + 'n", prog)') + NL +
    '            return: 1' + NL +
    '        ---' + NL +
    '        i := i + 1U' + NL +
    '    ---' + NL +
    '    i := 0U' + NL +
    '    while: i < count' + NL +
    '        int: later 0')

print('P05: quoted specials emitted through the encoder')
edit(P05, [
    ('                        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "' + BS + Q + '") != 0 || rs_buf_put(@ rbuf, @ rlen, @ rcap, myval, mylen) != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, "' + BS + Q + '") != 0',
     '                        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "' + BS + Q + '") != 0 || rs_jstr_encode(@ rbuf, @ rlen, @ rcap, myval, mylen) != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, "' + BS + Q + '") != 0'),
])

print('P05: call sites take changed_lens and rel_len')
edit(P05, [
    ('        if: rs_compare_or_write(out_path2, codes[i], code_lens[i], check_flag, changed, @ changed_n, rel, prog) != 0',
     '        if: rs_compare_or_write(out_path2, codes[i], code_lens[i], check_flag, changed, @ changed_n, @ changed_lens, rel, rln, prog) != 0'),
    ('    if: rs_compare_or_write(readme_path, rm_data, rm_len, check_flag, changed, @ changed_n, "spec/examples/operator_depth/README.md", prog) != 0',
     '    if: rs_compare_or_write(readme_path, rm_data, rm_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/operator_depth/README.md", c.strlen("spec/examples/operator_depth/README.md"), prog) != 0'),
    ('    if: rs_compare_or_write(ix_path, ix_data, ix_len, check_flag, changed, @ changed_n, "spec/examples/operator_depth/doc_examples/index.tsv", prog) != 0',
     '    if: rs_compare_or_write(ix_path, ix_data, ix_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/operator_depth/doc_examples/index.tsv", c.strlen("spec/examples/operator_depth/doc_examples/index.tsv"), prog) != 0'),
    ('    if: rs_compare_or_write(pl_path, pl_data, pl_len, check_flag, changed, @ changed_n, "spec/examples/operator_depth/doc_examples/places.tsv", prog) != 0',
     '    if: rs_compare_or_write(pl_path, pl_data, pl_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/operator_depth/doc_examples/places.tsv", c.strlen("spec/examples/operator_depth/doc_examples/places.tsv"), prog) != 0'),
    ('    if: rs_compare_or_write(crm_path, crm, c.strlen(crm), check_flag, changed, @ changed_n, "spec/examples/operator_depth/doc_examples/README.md", prog) != 0',
     '    if: rs_compare_or_write(crm_path, crm, c.strlen(crm), check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/operator_depth/doc_examples/README.md", c.strlen("spec/examples/operator_depth/doc_examples/README.md"), prog) != 0'),
    ('    if: rs_compare_or_write(vj_path, js_data, js_len, check_flag, changed, @ changed_n, "spec/validation/operator_depth_examples_20261127.json", prog) != 0',
     '    if: rs_compare_or_write(vj_path, js_data, js_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/validation/operator_depth_examples_20261127.json", c.strlen("spec/validation/operator_depth_examples_20261127.json"), prog) != 0'),
    ('        if: rs_jstr_encode(@ eb, @ el, @ ec, changed[k], c.strlen(changed[k])) != 0',
     '        if: rs_jstr_encode(@ eb, @ el, @ ec, changed[k], changed_lens[k]) != 0'),
])

print('P09: changed_lens array')
block(P09,
    '    char@@: changed c.calloc(24U, sizeof(char@))' + NL + '    size_t: changed_n 0U',
    '    char@@: changed c.calloc(24U, sizeof(char@))' + NL +
    '    size_t: changed_n 0U' + NL +
    '    size_t@: changed_lens c.calloc(24U, sizeof(size_t))')

print('P09: call sites take changed_lens and rel_len')
edit(P09, [
    ('        if: rs_compare_or_write(out_path2, codes[i], code_lens[i], check_flag, changed, @ changed_n, rel, prog) != 0',
     '        if: rs_compare_or_write(out_path2, codes[i], code_lens[i], check_flag, changed, @ changed_n, @ changed_lens, rel, c.strlen(rel), prog) != 0'),
    ('    if: rs_compare_or_write(readme_path, rm_data, rm_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/README.md", prog) != 0',
     '    if: rs_compare_or_write(readme_path, rm_data, rm_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/expression_slices/README.md", c.strlen("spec/examples/expression_slices/README.md"), prog) != 0'),
    ('    if: rs_compare_or_write(ix_path, ix_data, ix_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/index.tsv", prog) != 0',
     '    if: rs_compare_or_write(ix_path, ix_data, ix_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/expression_slices/doc_examples/index.tsv", c.strlen("spec/examples/expression_slices/doc_examples/index.tsv"), prog) != 0'),
    ('    if: rs_compare_or_write(pl_path, pl_data, pl_len, check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/places.tsv", prog) != 0',
     '    if: rs_compare_or_write(pl_path, pl_data, pl_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/expression_slices/doc_examples/places.tsv", c.strlen("spec/examples/expression_slices/doc_examples/places.tsv"), prog) != 0'),
    ('    if: rs_compare_or_write(crm_path, crm, c.strlen(crm), check_flag, changed, @ changed_n, "spec/examples/expression_slices/doc_examples/README.md", prog) != 0',
     '    if: rs_compare_or_write(crm_path, crm, c.strlen(crm), check_flag, changed, @ changed_n, @ changed_lens, "spec/examples/expression_slices/doc_examples/README.md", c.strlen("spec/examples/expression_slices/doc_examples/README.md"), prog) != 0'),
    ('    if: rs_compare_or_write(vj_path, js_data, js_len, check_flag, changed, @ changed_n, "spec/validation/expression_slices_examples_20261127.json", prog) != 0',
     '    if: rs_compare_or_write(vj_path, js_data, js_len, check_flag, changed, @ changed_n, @ changed_lens, "spec/validation/expression_slices_examples_20261127.json", c.strlen("spec/validation/expression_slices_examples_20261127.json"), prog) != 0'),
])

print('ALL PATCHES APPLIED')
