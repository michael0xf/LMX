import io

p = r'build2\coder-probes\registry-converter\registry_converter.lm2'
NL = chr(10)
s = io.open(p, encoding='utf-8', newline='').read()

# fix 1: the struct fields at 8-space (the in_struct append of trim)
old = (
'        if: in_struct != 0' + NL +
'            if: starts_with(trim, "end:", 4) != 0' + NL +
'                if: append_line(out, @ used, cap, trim, c.strlen(trim)) != 0' + NL +
'                    return: 2' + NL
)
assert s.count(old) == 1, ('fix1', s.count(old))
new = (
'        if: in_struct != 0' + NL +
'            if: starts_with(trim, "end:", 4) != 0' + NL +
'                if: append_str(out, "        ") != 0 || append_line(out, @ used, cap, trim, c.strlen(trim)) != 0' + NL +
'                    return: 2' + NL
)
s = s.replace(old, new)

# fix 2: the fnptr formals at 8-space and the return at 8-space
old = (
'    q := params' + NL +
'    while: q[0] != 0 && q[0] != 41' + NL +
'        if: q[0] = 59' + NL +
'            if: append_str(out, "\\n") != 0' + NL +
'                return: 1' + NL +
'            q := q + 1U' + NL +
'            while: q[0] = 32' + NL +
'                q := q + 1U' + NL +
'            continue' + NL +
'        ---' + NL +
'        if: append(out, @ used, cap, q, 1U) != 0' + NL +
'            return: 1' + NL +
'        q := q + 1U' + NL +
'    ---' + NL +
'    if: append_str(out, "\\n        return: ") != 0 || append_str(out, ret) != 0 || append_str(out, "\\n    ---\\n") != 0' + NL +
'        return: 1' + NL +
'    return: 0' + NL
)
assert s.count(old) == 1, ('fix2', s.count(old))
new = (
'    q := params' + NL +
'    if: append_str(out, "        ") != 0' + NL +
'        return: 1' + NL +
'    while: q[0] != 0 && q[0] != 41' + NL +
'        if: q[0] = 59' + NL +
'            if: append_str(out, "\\n        ") != 0' + NL +
'                return: 1' + NL +
'            q := q + 1U' + NL +
'            while: q[0] = 32' + NL +
'                q := q + 1U' + NL +
'            continue' + NL +
'        ---' + NL +
'        if: append(out, @ used, cap, q, 1U) != 0' + NL +
'            return: 1' + NL +
'        q := q + 1U' + NL +
'    ---' + NL +
'    if: append_str(out, "\\n        return: ") != 0 || append_str(out, ret) != 0 || append_str(out, "\\n    ---\\n") != 0' + NL +
'        return: 1' + NL +
'    return: 0' + NL
)
s = s.replace(old, new)

# fix 3: the fnptr head already appends ":\\n        " (verified in the file); check
i = s.find('append_str(out, ":\\n        ")')
print('fnptr head 8-space present:', i > 0)

# fix 4: the prototype fn: lines at 4-space
old = (
'        if: starts_with(trim, "fn:", 3) != 0' + NL +
'            if: in_prototype = 0' + NL +
'                if: append_line(out, @ used, cap, trim, c.strlen(trim)) != 0' + NL +
'                    return: 2' + NL +
'            continue' + NL
)
assert s.count(old) == 1, ('fix4', s.count(old))
new = (
'        if: starts_with(trim, "fn:", 3) != 0' + NL +
'            if: in_prototype = 0' + NL +
'                if: append_str(out, "    ") != 0 || append_line(out, @ used, cap, trim, c.strlen(trim)) != 0' + NL +
'                    return: 2' + NL +
'            continue' + NL
)
s = s.replace(old, new)

# fix 5: the struct record head at 4-space (the name line)
old = (
'            if: append_str(out, "    ") != 0 || append(out, @ used, cap, record_name, name_len) != 0 || append_str(out, ":\\n") != 0' + NL
)
assert s.count(old) == 1, ('fix5', s.count(old))

io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('all fixes applied')
