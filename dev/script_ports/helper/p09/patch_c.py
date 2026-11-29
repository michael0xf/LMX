import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build\register_expression_slices_examples.c'
t = io.open(P, encoding='utf-8', newline='').read()
lines = t.split('\n')
assert lines[164].startswith('int rs_buf_str(char **'), repr(lines[164][:60])
NL = chr(92) + 'n'  # backslash + n, two characters
lines.insert(165, '    fprintf(stderr, "BUFSTR text=%p len=%zu' + NL + '", (void*) l2_p1_3_text, *l2_p1_1_len);')
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('patched')
