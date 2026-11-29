import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\register_operator_depth_examples.lm2'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
NL = chr(10)
BS = chr(92)
Q = chr(34)

def find(marker, start=0):
    for i in range(start, len(lines)):
        if marker in lines[i]:
            return i
    return -1

# --- A. quotes around receipt member keys ---
e = find('if: rs_jstr_encode(@ rbuf, @ rlen, @ rcap, wkeys[mi], wklens[mi]) != 0')
assert e > 0, 'A: encode line not found'
# the encode is inside: if: ... != 0 / return: 1 / --- ; then the ": " buf_str if/return/---
q_pre = '                if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ' + Q + BS + Q + Q + ') != 0'
lines[e:e] = [q_pre, '                    return: 1', '                ---']
e = find('if: rs_jstr_encode(@ rbuf, @ rlen, @ rcap, wkeys[mi], wklens[mi]) != 0')
colon = find('if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ": ") != 0', e)
assert colon > 0, 'A: colon line not found'
lines[colon] = lines[colon].replace('": ")', BS + Q + ': ' + Q + ')')
print('A done')

# --- B. presence flags declarations after int: quoted 1 (inside the receipt walk) ---
b = find('int: quoted 1')
assert b > 0, 'B: quoted decl not found'
ind = '                '
flags = ['int: have_sha 0', 'int: have_md 0', 'int: have_block 0', 'int: have_line 0', 'int: have_sms 0']
lines[b + 1:b + 1] = [ind + f for f in flags]
print('B done')

# --- C. set flags at each special mylen assignment ---
pairs = [('mylen := 64U', 'have_sha := 1'), ('mylen := 38U', 'have_md := 1'),
         ('mylen := c.strlen(fnum)', 'have_block := 1'), ('mylen := c.strlen(flnum)', 'have_line := 1')]
# source_markdown_sync sets myval := "PASS"; mylen := 4U — find the special one by the PASS value
for marker, flag in pairs:
    k = find(marker)
    assert k > 0, 'C: ' + marker + ' not found'
    lines.insert(k + 1, '                    ' + flag)
k = find('myval := "PASS"')
assert k > 0, 'C: PASS not found'
lines.insert(k + 2, '                    have_sms := 1')
print('C done')

# --- D. appended chain: conditional comma+content per missing key ---
d = find('if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",')
assert d > 0, 'D: appended chain line not found'
# the chain is one long line + return: 1 + ---
# keep the leading separator emission: on first (kept=0) the old code emitted "\n      " earlier already;
# the old chain line starts with ',\n      "sha256"' — commas join to the preceding member or the empty fallback.
newblock = []
ind = '        '
newblock.append(ind + 'if: have_sha = 0')
newblock.append(ind + '    if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",' + BS + 'n      ' + Q + 'sha256' + Q + ': ' + Q + '") != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, hexs) != 0')
newblock.append(ind + '        return: 1')
newblock.append(ind + '    ---')
newblock.append(ind + 'if: have_md = 0')
newblock.append(ind + '    if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",' + BS + 'n      ' + Q + 'markdown' + Q + ': ' + Q + 'spec/examples/operator_depth/README.md' + Q + '") != 0')
newblock.append(ind + '        return: 1')
newblock.append(ind + '    ---')
newblock.append(ind + 'if: have_block = 0')
newblock.append(ind + '    if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",' + BS + 'n      ' + Q + 'block' + Q + ': ") != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, fnum) != 0')
newblock.append(ind + '        return: 1')
newblock.append(ind + '    ---')
newblock.append(ind + 'if: have_line = 0')
newblock.append(ind + '    if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",' + BS + 'n      ' + Q + 'line' + Q + ': ") != 0 || rs_buf_str(@ rbuf, @ rlen, @ rcap, flnum) != 0')
newblock.append(ind + '        return: 1')
newblock.append(ind + '    ---')
newblock.append(ind + 'if: have_sms = 0')
newblock.append(ind + '    if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ",' + BS + 'n      ' + Q + 'source_markdown_sync' + Q + ': ' + Q + 'PASS' + Q + ') != 0')
newblock.append(ind + '        return: 1')
newblock.append(ind + '    ---')
# drop the old chain line and its return/--- (the trailing } moves to a separate emission)
# old: line d (chain incl. trailing "\n    }"), d+1 return: 1, d+2 ---
newblock.append(ind + 'if: rs_buf_str(@ rbuf, @ rlen, @ rcap, ' + Q + BS + 'n    ' + '}' + Q + ') != 0')
newblock.append(ind + '    return: 1')
newblock.append(ind + '---')
lines[d:d + 3] = newblock
print('D done')

io.open(P, 'w', encoding='utf-8', newline='').write(NL.join(lines))
print('patch r4 phase applied')
