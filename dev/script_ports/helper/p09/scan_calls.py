import re
P = 'build2/helper-ports-20261129/p09/register_expression_slices_examples.lm2'
t = open(P, encoding='utf-8').read()
BQ = ord('"')
BS = ord('\\')
for m in re.finditer(r'txt_cat3\(|txt_cat\(|txt_path\(|os_path_dirname\(', t):
    name = t[m.start():m.end()]
    need = 3 if 'cat3' in name else 2
    i = m.end()
    depth = 1
    args = 1
    while depth > 0 and i < len(t):
        ch = t[i]
        if ch == '"':
            i += 1
            while i < len(t) and ord(t[i]) != BQ:
                if ord(t[i]) == BS:
                    i += 1
                i += 1
        elif ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        elif ch == ',' and depth == 1:
            args += 1
        i += 1
    if args != need:
        line = t.count('\n', 0, m.start()) + 1
        print('line', line, name, 'args', args, 'need', need)
print('scan done')
