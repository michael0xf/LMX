import io, re, sys

P05 = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\register_operator_depth_examples.lm2'
text = io.open(P05, encoding='utf-8', newline='').read()

def cut_fn(name):
    global text
    start = text.index('fn: ' + name + ' ')
    # include preceding comment lines
    ls = text.rfind('\n#', 0, start)
    line_start = text.rfind('\n', 0, start) + 1
    head = text[:line_start]
    seg = text[line_start:]
    s2 = seg.index('fn: ' + name + ' ')
    e2 = seg.index('end: ' + name + '\n') + len('end: ' + name + '\n')
    text = head + seg[:s2] + seg[e2:]

# 1. remove rs_ind and rs_obj_next and rs_jdump (part carries ind/obj_next; emit replaces jdump)
for n in ('rs_jdump', 'rs_obj_next', 'rs_ind'):
    cut_fn(n)

def rep(old, new, what):
    global text
    if old not in text:
        sys.stderr.write('MISSING SEGMENT: ' + what + '\n')
        sys.exit(1)
    text = text.replace(old, new, 1)

# 2. declarations: length-carrying arrays and pathlib outputs
rep('''    char@@: ids 0
    char@@: notes 0
    char@@: sources 0
    char@@: hexes 0''',
'''    char@@: ids 0
    size_t@: id_lens 0
    char@@: notes 0
    size_t@: note_lens 0
    char@@: sources 0
    size_t@: source_lens 0
    char@@: names 0
    char@@: rels 0
    char@@: hexes 0''', 'decls')

# 3. calloc + guard
rep('''    ids := c.calloc(count + 1U, sizeof(char@))
    notes := c.calloc(count + 1U, sizeof(char@))
    sources := c.calloc(count + 1U, sizeof(char@))
    hexes := c.calloc(count + 1U, sizeof(char@))''',
'''    ids := c.calloc(count + 1U, sizeof(char@))
    id_lens := c.calloc(count + 1U, c.sizeof(c.size_t))
    notes := c.calloc(count + 1U, sizeof(char@))
    note_lens := c.calloc(count + 1U, c.sizeof(c.size_t))
    sources := c.calloc(count + 1U, sizeof(char@))
    source_lens := c.calloc(count + 1U, c.sizeof(c.size_t))
    names := c.calloc(count + 1U, sizeof(char@))
    rels := c.calloc(count + 1U, sizeof(char@))
    hexes := c.calloc(count + 1U, sizeof(char@))''', 'calloc')

rep('''    if: sorted = 0 || cases = 0 || case_from = 0 || case_to = 0 || ids = 0 || notes = 0 || sources = 0 || hexes = 0 || first_lines = 0 || rc_data = 0 || rc_len = 0 || codes = 0 || code_lens = 0''',
'''    if: sorted = 0 || cases = 0 || case_from = 0 || case_to = 0 || ids = 0 || id_lens = 0 || notes = 0 || note_lens = 0 || sources = 0 || source_lens = 0 || names = 0 || rels = 0 || hexes = 0 || first_lines = 0 || rc_data = 0 || rc_len = 0 || codes = 0 || code_lens = 0''', 'guard')

# 4. positive member: array, or an empty object / empty string for zero cases
rep('''    int: st 0
    size_t: walk pos_at
    cases := c.calloc(1U, sizeof(char@))''' if False else '''    st := 1
    if: cases_data[walk] = 91
        size_t: after_arr 0U''',
'''    st := 0
    if: cases_data[walk] = 123
        size_t: eobj 0U
        if: dj_span(cases_data, cases_len, walk, @ eobj) = 0
            return: 1
        ---
        if: dj_ws(cases_data, cases_len, walk + 1U) + 1U = eobj
            st := 2
        ---
    ---
    if: st = 0 && cases_data[walk] = 34
        char@: dstr 0
        size_t: dlen 0U
        size_t: daft 0U
        if: rs_jstr_decode(cases_data, cases_len, walk, @ dstr, @ dlen, @ daft) != 0
            return: 1
        ---
        if: dlen = 0U
            st := 2
        ---
        c.free(dstr)
    ---
    if: st = 0
        st := 1
    ---
    if: cases_data[walk] = 91
        size_t: after_arr 0U''', 'positive-type')

# 5. the collect loop: decoded strings, note str() rendering, pathlib parts
rep('''    i := 0U
    while: i < count
        char@: dec 0
        size_t: dlen 0U
        size_t: va 0U
        size_t: va2 0U
        if: dj_property(cases_data, cases_len, case_from[i], "id", @ va, @ va2) != 1
            return: 1
        ---
        if: dj_string(cases_data, cases_len, va, @ dec, @ dlen, @ va2) != 0
            return: 1
        ---
        ids[i] := txt_cat3("operator_depth__", dec, "")
        c.free(dec)
        if: dj_property(cases_data, cases_len, case_from[i], "note_ru", @ va, @ va2) != 1
            return: 1
        ---
        if: dj_string(cases_data, cases_len, va, @ dec, @ dlen, @ va2) != 0
            return: 1
        ---
        notes[i] := dec
        if: dj_property(cases_data, cases_len, case_from[i], "source", @ va, @ va2) != 1
            return: 1
        ---
        if: dj_string(cases_data, cases_len, va, @ dec, @ dlen, @ va2) != 0
            return: 1
        ---
        sources[i] := dec
        i := i + 1U
    ---''',
'''    i := 0U
    while: i < count
        char@: dec 0
        size_t: dlen 0U
        size_t: va 0U
        size_t: va2 0U
        if: dj_property(cases_data, cases_len, case_from[i], "id", @ va, @ va2) != 1
            c.fprintf(c.stderr, "%s: error: a case has no id\\n", prog)
            return: 1
        ---
        size_t: idpos dj_ws(cases_data, cases_len, va)
        if: cases_data[idpos] != 34
            c.fprintf(c.stderr, "%s: error: id is not a string\\n", prog)
            return: 1
        ---
        if: rs_jstr_decode(cases_data, cases_len, idpos, @ dec, @ dlen, @ va2) != 0
            c.fprintf(c.stderr, "%s: error: invalid id string\\n", prog)
            return: 1
        ---
        ids[i] := txt_cat3("operator_depth__", dec, "")
        id_lens[i] := c.strlen(ids[i])
        c.free(dec)
        if: dj_property(cases_data, cases_len, case_from[i], "note_ru", @ va, @ va2) != 1
            c.fprintf(c.stderr, "%s: error: a case has no note_ru\\n", prog)
            return: 1
        ---
        size_t: npos dj_ws(cases_data, cases_len, va)
        char: nc cases_data[npos]
        if: nc = 34
            if: rs_jstr_decode(cases_data, cases_len, npos, @ dec, @ dlen, @ va2) != 0
                c.fprintf(c.stderr, "%s: error: invalid note_ru string\\n", prog)
                return: 1
            ---
            notes[i] := dec
            note_lens[i] := dlen
        else:
            size_t: nt 0U
            if: dj_span(cases_data, cases_len, npos, @ nt) = 0
                return: 1
            ---
            if: nc = 116 || nc = 102 || nc = 110
                if: nc = 116
                    notes[i] := txt_dup("True")
                ---
                if: nc = 102
                    notes[i] := txt_dup("False")
                ---
                if: nc = 110
                    notes[i] := txt_dup("None")
                ---
            else:
                char@: nb 0
                size_t: nbl 0U
                size_t: nbc 0U
                if: rs_jnum(cases_data, npos, nt, @ nb, @ nbl, @ nbc) != 0
                    return: 1
                ---
                nb[nbl] := (cast: (char) 0)
                notes[i] := txt_dup(nb)
                c.free(nb)
            ---
            note_lens[i] := c.strlen(notes[i])
        ---
        if: dj_property(cases_data, cases_len, case_from[i], "source", @ va, @ va2) != 1
            c.fprintf(c.stderr, "%s: error: a case has no source\\n", prog)
            return: 1
        ---
        size_t: spos dj_ws(cases_data, cases_len, va)
        if: cases_data[spos] != 34
            c.fprintf(c.stderr, "%s: error: source is not a string\\n", prog)
            return: 1
        ---
        if: rs_jstr_decode(cases_data, cases_len, spos, @ dec, @ dlen, @ va2) != 0
            c.fprintf(c.stderr, "%s: error: invalid source string\\n", prog)
            return: 1
        ---
        sources[i] := dec
        source_lens[i] := dlen
        # pathlib: split on / and \\, drop empty parts and ".", keep "..";
        # the name is the part after the last separator; an absolute source
        # refuses later at relative_to (both sides exit 1 before writing)
        size_t: sl dlen
        size_t: lastp 0U
        size_t: k 0U
        while: k < sl
            if: dec[k] = 47 || dec[k] = 92
                lastp := k + 1U
            ---
            k := k + 1U
        ---
        names[i] := txt_dup(dec + lastp)
        size_t: plen 0U
        size_t: pcap 0U
        char@: pbuf 0
        if: rs_buf_str(@ pbuf, @ plen, @ pcap, "spec/examples/operator_depth") != 0
            return: 1
        ---
        k := 0U
        size_t: part_from 0U
        while: k <= sl
            if: k = sl || dec[k] = 47 || dec[k] = 92
                size_t: plen_part k - part_from
                int: keep 1
                if: plen_part = 0U
                    keep := 0
                ---
                if: keep != 0 && plen_part = 1U && dec[part_from] = 46
                    keep := 0
                ---
                if: keep != 0
                    if: rs_buf_str(@ pbuf, @ plen, @ pcap, "/") != 0 || rs_buf_put(@ pbuf, @ plen, @ pcap, dec + part_from, plen_part) != 0
                        return: 1
                    ---
                ---
                part_from := k + 1U
            ---
            k := k + 1U
        ---
        rels[i] := pbuf
        i := i + 1U
    ---''', 'collect-loop')

# 6. the read loop: pathlib read path plus the NUL refusal
rep('''    i := 0U
    while: i < count
        char@: path txt_cat3(examples_dir, "/", sources[i])
        size_t: raw_len 0U
        char@: raw 0
        char@: norm 0
        size_t: norm_len 0U
        if: rs_read_text(path, @ raw, @ raw_len) != 0
            c.fprintf(c.stderr, "%s: error: cannot read %s\\n", prog, path)
            return: 1
        ---''',
'''    i := 0U
    while: i < count
        size_t: rlen 0U
        size_t: rcap 0U
        char@: path 0
        size_t: k 0U
        size_t: sl source_lens[i]
        char@: dec sources[i]
        if: rs_buf_str(@ path, @ rlen, @ rcap, examples_dir) != 0
            return: 1
        ---
        size_t: part_from 0U
        while: k <= sl
            if: k = sl || dec[k] = 47 || dec[k] = 92
                size_t: plen_part k - part_from
                int: keep 1
                if: plen_part = 0U
                    keep := 0
                ---
                if: keep != 0 && plen_part = 1U && dec[part_from] = 46
                    keep := 0
                ---
                if: keep != 0
                    if: rs_buf_str(@ path, @ rlen, @ rcap, "/") != 0 || rs_buf_put(@ path, @ rlen, @ rcap, dec + part_from, plen_part) != 0
                        return: 1
                    ---
                ---
                part_from := k + 1U
            ---
            k := k + 1U
        ---
        if: c.memchr(path, 0, rlen + 1U) != 0
            c.fprintf(c.stderr, "%s: error: a path contains NUL\\n", prog)
            return: 1
        ---
        size_t: raw_len 0U
        char@: raw 0
        char@: norm 0
        size_t: norm_len 0U
        if: rs_read_text(path, @ raw, @ raw_len) != 0
            c.fprintf(c.stderr, "%s: error: cannot read %s\\n", prog, path)
            return: 1
        ---''', 'read-loop')

# 7. README blocks: name and note by length (NUL-safe)
rep('''        if: rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, "\\n### ") != 0 || rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, sources[i]) != 0 || rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, "\\n\\n") != 0 || rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, notes[i]) != 0 || rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, "\\n\\n```lmx\\n") != 0''',
'''        if: rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, "\\n### ") != 0 || rs_buf_put(@ rm_data, @ rm_len, @ rm_cap, names[i], c.strlen(names[i])) != 0 || rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, "\\n\\n") != 0 || rs_buf_put(@ rm_data, @ rm_len, @ rm_cap, notes[i], note_lens[i]) != 0 || rs_buf_str(@ rm_data, @ rm_len, @ rm_cap, "\\n\\n```lmx\\n") != 0''', 'readme-blocks')

# 8. the receipt member walk: deduped decoded keys, seven replaced keys,
#    everything else re-emitted from the parsed value
rep('''        st2 := rs_obj_next(cases_data, cases_len, case_from[i] + 1U, @ kf, @ kt, @ vf, @ vt, @ ma)
        while: st2 = 0
            if: first != 0
                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\n      ") != 0
                    return: 1
                ---
                first := 0
            else:
                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",\\n      ") != 0
                    return: 1
                ---
            ---
            if: rs_buf_put(@ rbuf, @ rlen, @ rcap, cases_data + kf, kt - kf) != 0
                return: 1
            ---
            if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ": ") != 0
                return: 1
            ---
            # id and source are replaced; everything else keeps its span
            size_t: kbytes kt - kf
            if: kbytes = 4U && c.memcmp(cases_data + kf, "\\"id\\"", 4U) = 0
                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\"") != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, fident) != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\"") != 0
                    return: 1
                ---
            else:
                if: kbytes = 8U && c.memcmp(cases_data + kf, "\\"source\\"", 8U) = 0
                    if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\"") != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, fpath) != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\"") != 0
                        return: 1
                    ---
                else:
                    if: rs_jdump(cases_data, cases_len, vf, 3, @ rbuf, @ rlen, @ rcap) != 0
                        return: 1
                    ---
                ---
            ---
            st2 := rs_obj_next(cases_data, cases_len, ma, @ kf, @ kt, @ vf, @ vt, @ ma)
        ---
        if: st2 != 1
            return: 1
        ---''',
'''        char@@: wkeys 0
        size_t@: wklens 0
        size_t@: wvfs 0
        size_t@: wvts 0
        size_t: wkept 0U
        if: rs_jobj_members(cases_data, cases_len, case_from[i], @ wkeys, @ wklens, @ wvfs, @ wvts, @ wkept) != 0
            return: 1
        ---
        size_t: mi 0U
        while: mi < wkept
            int: special 0
            char@: myval 0
            size_t: mylen 0U
            int: quoted 1
            if: wklens[mi] = 2U && c.memcmp(wkeys[mi], "id", 2U) = 0
                special := 1
                myval := ids[i]
                mylen := id_lens[i]
            ---
            if: special = 0 && wklens[mi] = 6U && c.memcmp(wkeys[mi], "source", 6U) = 0
                special := 1
                myval := fpath
                mylen := c.strlen(fpath)
            ---
            if: special = 0 && wklens[mi] = 6U && c.memcmp(wkeys[mi], "sha256", 6U) = 0
                special := 1
                myval := hexes[i]
                mylen := 64U
            ---
            if: special = 0 && wklens[mi] = 8U && c.memcmp(wkeys[mi], "markdown", 8U) = 0
                special := 1
                myval := "spec/examples/operator_depth/README.md"
                mylen := 38U
            ---
            if: special = 0 && wklens[mi] = 5U && c.memcmp(wkeys[mi], "block", 5U) = 0
                special := 1
                quoted := 0
                myval := fnum
                mylen := c.strlen(fnum)
            ---
            if: special = 0 && wklens[mi] = 4U && c.memcmp(wkeys[mi], "line", 4U) = 0
                special := 1
                quoted := 0
                myval := flnum
                mylen := c.strlen(flnum)
            ---
            if: special = 0 && wklens[mi] = 19U && c.memcmp(wkeys[mi], "source_markdown_sync", 19U) = 0
                special := 1
                myval := "PASS"
                mylen := 4U
            ---
            if: first != 0
                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\n      ") != 0
                    return: 1
                ---
                first := 0
            else:
                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",\\n      ") != 0
                    return: 1
                ---
            ---
            if: rs_jstr_encode(@ rbuf, @ rlen, @ rcap, wkeys[mi], wklens[mi]) != 0
                return: 1
            ---
            if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ": ") != 0
                return: 1
            ---
            if: special != 0
                if: quoted != 0
                    if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\"") != 0 || rs_buf_put(@ rbuf, @ rlen, @ rcap, myval, mylen) != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, "\\"") != 0
                        return: 1
                    ---
                else:
                    if: rs_buf_put(@ rbuf, @ rlen, @ rcap, myval, mylen) != 0
                        return: 1
                    ---
                ---
            else:
                if: rs_jemit(cases_data, cases_len, wvfs[mi], 3, @ rbuf, @ rlen, @ rcap) != 0
                    return: 1
                ---
            ---
            mi := mi + 1U
        ---
        size_t: ki 0U
        while: ki < wkept
            c.free(wkeys[ki])
            ki := ki + 1U
        ---
        c.free(wkeys)
        c.free(wklens)
        c.free(wvfs)
        c.free(wvts)''', 'receipt-walk')

# 9. fpath follows the joined relative path (source.relative_to(DOCS))
rep('''        char@: fpath txt_cat3("spec/examples/operator_depth/", sources[i], "")
        char@: fident ids[i]''',
'''        char@: fpath txt_dup(rels[i])
        char@: fident ids[i]''', 'fpath')

# 10. negative_cases and any other re-emit goes through rs_jemit
rep('''    if: rs_jdump(cases_data, cases_len, neg_at, 1, @ js_data, @ js_len, @ js_cap) != 0''',
'''    if: rs_jemit(cases_data, cases_len, neg_at, 1, @ js_data, @ js_len, @ js_cap) != 0''', 'negative-emit')

# 11. the changed list is json-encoded
rep('''        c.fprintf(c.stdout, "\\"%s\\"", changed[k])''',
'''        char@: eb 0
        size_t: el 0U
        size_t: ec 0U
        if: rs_buf_str(@ eb, @ el, @ ec, "") != 0
            return: 1
        ---
        if: rs_jstr_encode(@ eb, @ el, @ ec, changed[k], c.strlen(changed[k])) != 0
            return: 1
        ---
        eb[el] := (cast: (char) 0)
        c.fprintf(c.stdout, "\\"%s\\"", eb)
        c.free(eb)''', 'changed-encode')

io.open(P05, 'w', encoding='utf-8', newline='').write(text)
print('patched ok; lines', len(text.split('\n')))
