import io, re
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\register_operator_depth_examples.lm2'
t = io.open(P, encoding='utf-8', newline='').read()
NL = chr(10)
BS = chr(92)
Q = chr(34)

def rep(old, new, what):
    global t
    if old not in t:
        print('MISSING:', what)
        t = t  # keep going; report
        return False
    t = t.replace(old, new, 1)
    return True

# 1. the elem_end fix for the positive count walk (r1 walked dj_array_next from element starts)
rep('''        walk := dj_ws(cases_data, cases_len, walk + 1U)
        st := 2
        if: cases_data[walk] != 93
            count := 1U
            st := dj_array_next(cases_data, cases_len, walk, @ walk)
            while: st = 0
                if: cases_data[walk] = 93
                    st := 2
                else:
                    count := count + 1U
                    st := dj_array_next(cases_data, cases_len, walk, @ walk)
                ---
            ---
        ---
    ---''',
'''        walk := dj_ws(cases_data, cases_len, walk + 1U)
        st := 2
        if: cases_data[walk] != 93
            count := 1U
            size_t: elem_end 0U
            if: dj_span(cases_data, cases_len, walk, @ elem_end) = 0
                st := 1
            else:
                st := dj_array_next(cases_data, cases_len, elem_end, @ walk)
                while: st = 0
                    if: cases_data[walk] = 93
                        st := 2
                    else:
                        count := count + 1U
                        if: dj_span(cases_data, cases_len, walk, @ elem_end) = 0
                            st := 1
                        else:
                            st := dj_array_next(cases_data, cases_len, elem_end, @ walk)
                        ---
                    ---
                ---
            ---
        ---
    ---''', 'elem_end')

# 2. the r2-era walk (patch_p05_r2) inverted the dup condition and lacked quotes/last-value/have-flags.
#    Fix quotes around keys.
rep('                if: rs_jstr_encode(@ rbuf, @ rlen, @ rcap, kdec, kdlen) != 0' + NL +
    '                    return: 1' + NL +
    '                ---' + NL +
    '                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ": ") != 0',
    '                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "' + Q + '") != 0' + NL +
    '                    return: 1' + NL +
    '                ---' + NL +
    '                if: rs_jstr_encode(@ rbuf, @ rlen, @ rcap, kdec, kdlen) != 0' + NL +
    '                    return: 1' + NL +
    '                ---' + NL +
    '                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "' + Q + ': ") != 0', 'key quotes')

# 3. non-special members: emit the LAST occurrence value.
rep('                    if: rs_jemit(cases_data, cases_len, wvfs[mi], 3, @ rbuf, @ rlen, @ rcap) != 0',
    '                    size_t: lvf 0U' + NL +
    '                    size_t: lvt 0U' + NL +
    '                    if: rs_jobj_last_value(cases_data, cases_len, case_from[i], wkf, @ lvf, @ lvt) != 0' + NL +
    '                        return: 1' + NL +
    '                    ---' + NL +
    '                    if: rs_jemit(cases_data, cases_len, lvf, 3, @ rbuf, @ rlen, @ rcap) != 0', 'last-value')

# 4. presence flags for the appended keys.
rep('                int: special 0' + NL +
    '                char@: myval 0' + NL +
    '                size_t: mylen 0U' + NL +
    '                int: quoted 1' + NL +
    '                if: kdlen = 2U && c.memcmp(kdec, "id", 2U) = 0',
    '                int: special 0' + NL +
    '                char@: myval 0' + NL +
    '                size_t: mylen 0U' + NL +
    '                int: quoted 1' + NL +
    '                int: have_sha 0' + NL +
    '                int: have_md 0' + NL +
    '                int: have_block 0' + NL +
    '                int: have_line 0' + NL +
    '                int: have_sms 0' + NL +
    '                if: kdlen = 2U && c.memcmp(kdec, "id", 2U) = 0', 'flags-decl')
for key, var in (('sha256', 'have_sha'), ('markdown', 'have_md'), ('block', 'have_block'),
                 ('line', 'have_line'), ('source_markdown_sync', 'have_sms')):
    pass
# set the flags inside the special branches
rep('                if: special = 0 && kdlen = 6U && c.memcmp(kdec, "sha256", 6U) = 0' + NL +
    '                    special := 1' + NL +
    '                    myval := hexes[i]' + NL +
    '                    mylen := 64U',
    '                if: special = 0 && kdlen = 6U && c.memcmp(kdec, "sha256", 6U) = 0' + NL +
    '                    special := 1' + NL +
    '                    myval := hexes[i]' + NL +
    '                    mylen := 64U' + NL +
    '                    have_sha := 1', 'flag-sha')
rep('                    myval := "spec/examples/operator_depth/README.md"' + NL +
    '                    mylen := 38U',
    '                    myval := "spec/examples/operator_depth/README.md"' + NL +
    '                    mylen := 38U' + NL +
    '                    have_md := 1', 'flag-md')
rep('                if: special = 0 && kdlen = 5U && c.memcmp(kdec, "block", 5U) = 0' + NL +
    '                    special := 1' + NL +
    '                    quoted := 0' + NL +
    '                    myval := fnum' + NL +
    '                    mylen := c.strlen(fnum)',
    '                if: special = 0 && kdlen = 5U && c.memcmp(kdec, "block", 5U) = 0' + NL +
    '                    special := 1' + NL +
    '                    quoted := 0' + NL +
    '                    myval := fnum' + NL +
    '                    mylen := c.strlen(fnum)' + NL +
    '                    have_block := 1', 'flag-block')
rep('                if: special = 0 && kdlen = 4U && c.memcmp(kdec, "line", 4U) = 0' + NL +
    '                    special := 1' + NL +
    '                    quoted := 0' + NL +
    '                    myval := flnum' + NL +
    '                    mylen := c.strlen(flnum)',
    '                if: special = 0 && kdlen = 4U && c.memcmp(kdec, "line", 4U) = 0' + NL +
    '                    special := 1' + NL +
    '                    quoted := 0' + NL +
    '                    myval := flnum' + NL +
    '                    mylen := c.strlen(flnum)' + NL +
    '                    have_line := 1', 'flag-line')
rep('                if: special = 0 && kdlen = 19U && c.memcmp(kdec, "source_markdown_sync", 19U) = 0' + NL +
    '                    special := 1' + NL +
    '                    myval := "PASS"' + NL +
    '                    mylen := 4U',
    '                if: special = 0 && kdlen = 19U && c.memcmp(kdec, "source_markdown_sync", 19U) = 0' + NL +
    '                    special := 1' + NL +
    '                    myval := "PASS"' + NL +
    '                    mylen := 4U' + NL +
    '                    have_sms := 1', 'flag-sms')

# 5. the appended block must skip keys the case carried (conditional comma + content).
rep('        if: kept = 0U' + NL +
    '            if: rs_buf_str(@ rbuf, @ rlen, @ rcap, "' + BS + 'n      ") != 0' + NL +
    '                return: 1' + NL +
    '            ---' + NL +
    '            first := 0' + NL +
    '        ---' + NL +
    '        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",' + BS + 'n      ' + Q + 'sha256' + Q + ': ' + Q + '") != 0' + NL +
    '            return: 1' + NL +
    '        ---' + NL +
    '        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, hexs) != 0' + NL +
    '            return: 1' + NL +
    '        ---' + NL +
    '        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ' + Q + ',' + BS + 'n      ' + Q + 'markdown' + Q + ': ' + Q + 'spec/examples/operator_depth/README.md' + Q + ',' + BS + 'n      ' + Q + 'block' + Q + ': ') != 0' + NL +
    '            return: 1' + NL +
    '        ---' + NL +
    '        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, fnum) != 0' + NL +
    '            return: 1' + NL +
    '        ---' + NL +
    '        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ' + Q + ',' + BS + 'n      ' + Q + 'line' + Q + ': ') != 0' + NL +
    '            return: 1' + NL +
    '        ---' + NL +
    '        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, flnum) != 0' + NL +
    '            return: 1' + NL +
    '        ---' + NL +
    '        if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ' + Q + ',' + BS + 'n      ' + Q + 'source_markdown_sync' + Q + ': ' + Q + 'PASS' + Q + BS + 'n    }' + Q + ') != 0' + NL +
    '            return: 1' + NL +
    '        ---',
    'APPENDED-BLOCK-OLD', )  # marker only; real text may differ

io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('phase-1 fixes applied')
